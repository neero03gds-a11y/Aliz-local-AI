"""Ordered injected language stages with bounded candidate validation and cancellation."""
from __future__ import annotations
from dataclasses import dataclass
from threading import Event, RLock
from types import MappingProxyType
from typing import Mapping
from Language.contracts import StructuredLanguageInput, InputModality, InputFinality
from Language.Contracts.pipeline import LanguageStageAdapter, ProcessingStatus, StageName, StageResult
from Language.Input.Normalization.normalizer import NormalizedInput, normalize
from Language.Dialogue.state import DialogueSnapshot
from Language.Multilingual.contracts import MultilingualInput
from Language.UncertaintyRepair.contracts import UncertaintyReason, UncertaintyRecord
from Language.Morphology.contracts import CONTRACT as MORPHOLOGY
from Language.Syntax.contracts import CONTRACT as SYNTAX
from Language.Semantics.Lexical.contracts import CONTRACT as SEMANTICS
from Language.Semantics.Reference.contracts import CONTRACT as REFERENCE
from Language.Semantics.Intent.contracts import CONTRACT as INTENT
from Language.Semantics.Inference.contracts import CONTRACT as INFERENCE

CONTRACTS = (MORPHOLOGY, SYNTAX, SEMANTICS, REFERENCE, INTENT, INFERENCE)


class CancellationToken:
    def __init__(self, parent: CancellationToken | None = None) -> None:
        self._event = Event()
        self._parent = parent

    def cancel(self) -> None:
        self._event.set()

    @property
    def cancelled(self) -> bool:
        return self._event.is_set() or (self._parent is not None and self._parent.cancelled)


@dataclass(frozen=True, slots=True)
class StageRequest:
    input: NormalizedInput
    previous: tuple[StageResult, ...]
    context: DialogueSnapshot | None
    languages: MultilingualInput
    cancellation: CancellationToken


@dataclass(frozen=True, slots=True)
class PipelineResult:
    input: NormalizedInput
    stages: tuple[StageResult, ...]
    status: ProcessingStatus
    uncertainty: tuple[UncertaintyRecord, ...]

    def __post_init__(self) -> None:
        stages = tuple(self.stages)
        uncertainty = tuple(self.uncertainty)
        object.__setattr__(self, 'stages', stages)
        object.__setattr__(self, 'uncertainty', uncertainty)
        if not isinstance(self.input, NormalizedInput) or not isinstance(self.status, ProcessingStatus):
            raise TypeError('Typed pipeline output required.')
        if tuple(r.stage for r in stages) != tuple(c.stage for c in CONTRACTS):
            raise ValueError('All pipeline stages must be present in order.')
        if any(r.input_id != self.input.source.input_id for r in stages):
            raise ValueError('Stage result input binding mismatch.')
        if any(not isinstance(u, UncertaintyRecord) or u.input_id != self.input.source.input_id for u in uncertainty):
            raise ValueError('Uncertainty input binding mismatch.')
        statuses = {r.status for r in stages}
        expected = next((s for s in (ProcessingStatus.CANCELLED, ProcessingStatus.FAILED, ProcessingStatus.BLOCKED, ProcessingStatus.UNAVAILABLE, ProcessingStatus.AMBIGUOUS) if s in statuses), ProcessingStatus.CANDIDATE)
        if self.status is not expected:
            raise ValueError('Pipeline aggregate status must match stage results.')

    @property
    def actionable(self) -> bool:
        return False

    @property
    def canonical(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            'status': self.status.value,
            'input_id': self.input.source.input_id,
            'normalization': 'nfc_only',
            'normalization_changed': self.input.changed,
            'token_count': len(self.input.tokens),
            'stages': tuple({'stage': r.stage.value, 'status': r.status.value, 'candidate_count': len(r.candidates), 'reason': ('adapter_reported_status' if r.reason not in {'', 'cancelled', 'transcript_not_final', 'dependency_not_available', 'awaiting_knowledge_or_provider', 'adapter_contract_or_execution_error'} else r.reason)} for r in self.stages),
            'uncertainty_count': len(self.uncertainty),
            'semantic_understanding_verified': False,
            'actionable': False,
            'canonical': False,
        })


class LanguagePipeline:
    MAX_ACTIVE = 8

    def __init__(self, adapters: Mapping[StageName, LanguageStageAdapter] | None = None) -> None:
        copied = dict(adapters or {})
        for stage, adapter in copied.items():
            if not isinstance(stage, StageName) or getattr(adapter, 'stage', None) is not stage or not callable(getattr(adapter, 'analyze', None)):
                raise ValueError('Adapter registration requires matching typed stage and analyze method.')
        self._adapters = MappingProxyType(copied)
        self._active: dict[CancellationToken, CancellationToken] = {}
        self._ready = False
        self._epoch = 0
        self._completed = 0
        self._lock = RLock()

    def start(self) -> None:
        with self._lock:
            if not self._ready:
                self._epoch += 1
                self._completed = 0
            self._ready = True

    def stop(self) -> None:
        with self._lock:
            self._ready = False
            self._epoch += 1
            for internal in self._active:
                internal.cancel()

    def diagnostic(self) -> Mapping[str, object]:
        with self._lock:
            return MappingProxyType({'ready': self._ready, 'registered_adapter_count': len(self._adapters), 'active_count': len(self._active), 'completed_count': self._completed, 'semantic_understanding_verified': False, 'default_backend': 'awaiting_knowledge_or_provider', 'retains_input_after_run': False})

    def run(self, source: StructuredLanguageInput, *, context: DialogueSnapshot | None = None, cancellation: CancellationToken | None = None, languages: MultilingualInput | None = None) -> PipelineResult:
        if not isinstance(source, StructuredLanguageInput):
            raise TypeError('Pipeline requires StructuredLanguageInput.')
        if context is not None and (not isinstance(context, DialogueSnapshot) or source.conversation_id != context.session_id):
            raise ValueError('Dialogue context must match the input conversation.')
        if cancellation is not None and not isinstance(cancellation, CancellationToken):
            raise TypeError('Typed cancellation token required.')
        public_token = cancellation or CancellationToken()
        internal = CancellationToken(public_token)
        with self._lock:
            if not self._ready:
                raise RuntimeError('Language pipeline is stopped.')
            if len(self._active) >= self.MAX_ACTIVE:
                raise ValueError('Language pipeline concurrency limit reached.')
            self._active[internal] = public_token
            epoch = self._epoch
        try:
            normalized = normalize(source)
            language_input = languages or MultilingualInput(source.input_id, len(normalized.text))
            if not isinstance(language_input, MultilingualInput) or language_input.input_id != source.input_id or language_input.text_length != len(normalized.text):
                raise ValueError('Language spans must bind to this normalized input.')
            results: list[StageResult] = []
            def cancelled() -> bool:
                if public_token.cancelled:
                    internal.cancel()
                return internal.cancelled
            for contract in CONTRACTS:
                reason = ''
                status = ProcessingStatus.UNAVAILABLE
                if cancelled():
                    reason, status = 'cancelled', ProcessingStatus.CANCELLED
                elif source.modality is not InputModality.TEXT and source.finality is not InputFinality.FINAL:
                    reason, status = 'transcript_not_final', ProcessingStatus.BLOCKED
                elif any(next(r for r in results if r.stage is dependency).status not in (ProcessingStatus.CANDIDATE, ProcessingStatus.AMBIGUOUS) for dependency in contract.dependencies):
                    reason, status = 'dependency_not_available', ProcessingStatus.BLOCKED
                elif contract.stage not in self._adapters:
                    reason = 'awaiting_knowledge_or_provider'
                if reason:
                    results.append(StageResult(source.input_id, contract.stage, status, reason=reason))
                    continue
                request = StageRequest(normalized, tuple(results), context, language_input, internal)
                try:
                    result = self._adapters[contract.stage].analyze(request)
                    self._validate_result(result, contract.stage, normalized, results)
                except Exception:
                    # Do not leak provider exceptions, secrets, raw text or partial output.
                    result = StageResult(source.input_id, contract.stage, ProcessingStatus.FAILED, reason='adapter_contract_or_execution_error')
                if cancelled():
                    result = StageResult(source.input_id, contract.stage, ProcessingStatus.CANCELLED, reason='cancelled')
                results.append(result)
            with self._lock:
                invalidated = cancelled() or not self._ready or epoch != self._epoch
                if invalidated:
                    results = [StageResult(source.input_id, c.stage, ProcessingStatus.CANCELLED, reason='cancelled') for c in CONTRACTS]
                else:
                    self._completed += 1
            uncertainty = tuple(UncertaintyRecord(source.input_id, r.stage.value, (UncertaintyReason.AMBIGUOUS if r.status is ProcessingStatus.AMBIGUOUS else UncertaintyReason.SOURCE_UNAVAILABLE,), tuple(c.candidate_id for c in r.candidates)) for r in results if r.status in (ProcessingStatus.AMBIGUOUS, ProcessingStatus.UNAVAILABLE, ProcessingStatus.BLOCKED, ProcessingStatus.FAILED))
            statuses = {r.status for r in results}
            status = next((s for s in (ProcessingStatus.CANCELLED, ProcessingStatus.FAILED, ProcessingStatus.BLOCKED, ProcessingStatus.UNAVAILABLE, ProcessingStatus.AMBIGUOUS) if s in statuses), ProcessingStatus.CANDIDATE)
            return PipelineResult(normalized, tuple(results), status, uncertainty)
        finally:
            with self._lock:
                self._active.pop(internal, None)

    @staticmethod
    def _validate_result(result: StageResult, stage: StageName, normalized: NormalizedInput, previous: list[StageResult]) -> None:
        if not isinstance(result, StageResult) or result.input_id != normalized.source.input_id or result.stage is not stage:
            raise ValueError('Adapter result binding mismatch.')
        known = {c.candidate_id for r in previous for c in r.candidates}
        current = {c.candidate_id for c in result.candidates}
        if known & current:
            raise ValueError('Candidate identifiers must be unique across stages.')
        for candidate in result.candidates:
            if candidate.span is not None and candidate.span.end > len(normalized.text):
                raise ValueError('Adapter candidate span exceeds normalized text.')
            if any(reference not in known for reference in candidate.references):
                raise ValueError('Candidate reference does not identify an upstream candidate.')
