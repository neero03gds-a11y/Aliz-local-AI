"""Core-owned Language lifecycle, legacy envelopes and opt-in typed pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Language.Runtime import LanguagePipeline, PipelineResult, CancellationToken
from Language.Contracts import StageName, LanguageStageAdapter
from Language.Dialogue import DialogueStateService, DialogueSnapshot
from Language.Input.Speech import SpeechStateService
from Language.Multilingual import MultilingualInput
from Language.Generation.MeaningDiff import SurfaceVerification, verify_surface
from Language.Generation.Planning.meaning import ContentResponsePlan, ResponseMeaning
from Language.Generation.Realization.controlled import ControlledResponse, realize_controlled
from Language.Generation.MeaningDiff.semantic import RoundTripReading

from Language.contracts import (
    InputModality,
    InputFinality,
    LanguagePreparation,
    MeaningDiff,
    ResponsePlan,
    StructuredLanguageInput,
    StructuredMeaning,
)


class LanguageDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class LanguageDomainSnapshot:
    state: LanguageDomainState
    prepared_input_count: int
    prepared_response_count: int
    semantic_interpretation_active: bool = False
    retains_content: bool = False
    registered_adapter_count: int = 0
    pipeline_completed_count: int = 0
    pipeline_active_count: int = 0
    dialogue_session_count: int = 0
    speech_transcript_count: int = 0

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "prepared_input_count": self.prepared_input_count,
                "prepared_response_count": self.prepared_response_count,
                "semantic_interpretation_active": self.semantic_interpretation_active,
                "retains_content": self.retains_content,
                "framework": "typed_pipeline",
                "registered_adapter_count": self.registered_adapter_count,
                "pipeline_completed_count": self.pipeline_completed_count,
                "pipeline_active_count": self.pipeline_active_count,
                "dialogue_session_count": self.dialogue_session_count,
                "speech_transcript_count": self.speech_transcript_count,
                "semantic_understanding_verified": False,
                "controlled_generation": {
                    "content_plan_available": True,
                    "structured_meaning_diff_available": True,
                    "natural_language_round_trip_active": False,
                    "changed_candidate_release_enabled": False,
                    "fallback": "lossless_structured_content",
                    "automatic_api_call": False,
                },
            }
        )


class LanguageDomain:
    """Preserve legacy envelopes and own bounded, provider-free framework services."""

    def __init__(self, *, adapters: Mapping[StageName, LanguageStageAdapter] | None = None) -> None:
        self._state = LanguageDomainState.CREATED
        self._prepared_inputs = 0
        self._prepared_responses = 0
        self._lock = RLock()
        self._pipeline = LanguagePipeline(adapters)
        self._dialogue = DialogueStateService()
        self._speech = SpeechStateService()

    def start(self) -> LanguageDomainSnapshot:
        with self._lock:
            if self._state is LanguageDomainState.READY:
                return self.snapshot
            self._prepared_inputs = 0
            self._prepared_responses = 0
            self._pipeline.start()
            self._dialogue.start()
            self._speech.start()
            self._state = LanguageDomainState.READY
            return self.snapshot

    def stop(self) -> LanguageDomainSnapshot:
        with self._lock:
            self._pipeline.stop()
            self._dialogue.stop()
            self._speech.stop()
            self._state = LanguageDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> LanguageDomainSnapshot:
        with self._lock:
            pipeline = self._pipeline.diagnostic()
            speech = self._speech.diagnostic()
            return LanguageDomainSnapshot(
                self._state, self._prepared_inputs, self._prepared_responses,
                retains_content=bool(self._dialogue.session_count or speech["retained_transcript_count"]),
                registered_adapter_count=pipeline["registered_adapter_count"],
                pipeline_completed_count=pipeline["completed_count"],
                pipeline_active_count=pipeline["active_count"],
                dialogue_session_count=self._dialogue.session_count,
                speech_transcript_count=speech["retained_transcript_count"],
            )

    def prepare_input(
        self,
        *,
        request_id: str,
        source: str,
        modality: InputModality,
        text: str,
        conversation_id: str | None = None,
        requested_at: datetime | None = None,
        finality: InputFinality | None = None,
    ) -> LanguagePreparation:
        with self._lock:
            self._require_ready()
            language_input = StructuredLanguageInput(
                request_id=request_id,
                source=source,
                modality=modality,
                text=text,
                conversation_id=conversation_id,
                requested_at=requested_at,
                finality=finality,
            )
            prepared = LanguagePreparation(language_input, StructuredMeaning(language_input.input_id))
            self._prepared_inputs += 1
            return prepared

    def prepare_response(
        self, *, request_id: str, text: str, origin: str
    ) -> tuple[ResponsePlan, MeaningDiff]:
        with self._lock:
            self._require_ready()
            plan = ResponsePlan(request_id=request_id, text=text, origin=origin)
            result = plan, MeaningDiff(plan.plan_id)
            self._prepared_responses += 1
            return result

    @property
    def dialogue(self) -> DialogueStateService:
        return self._dialogue

    @property
    def speech(self) -> SpeechStateService:
        return self._speech

    def pipeline_diagnostic(self) -> Mapping[str, object]:
        return self._pipeline.diagnostic()

    def process_input(
        self, language_input: StructuredLanguageInput, *,
        context: DialogueSnapshot | None = None,
        cancellation: CancellationToken | None = None,
        languages: MultilingualInput | None = None,
    ) -> PipelineResult:
        with self._lock:
            self._require_ready()
        # Do not hold the domain lock during an injected adapter: stop must cancel.
        return self._pipeline.run(language_input, context=context, cancellation=cancellation, languages=languages)

    def verify_response(self, plan: ResponsePlan, *, expected_text: str) -> SurfaceVerification:
        with self._lock:
            self._require_ready()
        return verify_surface(plan, expected_text=expected_text)

    def plan_response_content(self, *, request_id: str, meaning: ResponseMeaning) -> ContentResponsePlan:
        with self._lock:
            self._require_ready()
            return ContentResponsePlan(request_id=request_id, meaning=meaning)

    def realize_response_content(self, plan: ContentResponsePlan, *, candidate_text: str | None = None,
                                 reading: RoundTripReading | None = None) -> ControlledResponse:
        with self._lock:
            self._require_ready()
            result = realize_controlled(plan, candidate_text=candidate_text, reading=reading)
            self._prepared_responses += 1
            return result

    def _require_ready(self) -> None:
        if self._state is not LanguageDomainState.READY:
            raise RuntimeError("Language domain operations require READY state.")
