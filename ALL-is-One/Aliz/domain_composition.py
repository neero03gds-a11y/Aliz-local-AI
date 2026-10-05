"""Lifecycle composition for passive, non-authoritative Alíz domains."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Capabilities.ExternalRuntime import DisabledExternalRuntime
from Cognition import LocalCognitionDomain
from Core.cognition_evidence import CognitionStatement
from Core.hybrid_cognition import HybridCognitionResult
from Core.response_composition import ResponseLanguage
from Knowledge.domain import KnowledgeDomain
from Language import InputModality, LanguageDomain, LanguagePreparation, MeaningDiff, ResponsePlan
from Learning import LearningDomain
from Memory import MemoryDomain
from Neural import NeuralRuntime


class AlizDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class AlizDomainSnapshot:
    state: AlizDomainState
    language: Mapping[str, object]
    cognition: Mapping[str, object]
    knowledge: Mapping[str, object]
    memory: Mapping[str, object]
    learning: Mapping[str, object]
    neural: Mapping[str, object]
    external_runtime: Mapping[str, object]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "language": dict(self.language),
                "cognition": dict(self.cognition),
                "knowledge": dict(self.knowledge),
                "memory": dict(self.memory),
                "learning": dict(self.learning),
                "neural": dict(self.neural),
                "external_runtime": dict(self.external_runtime),
            }
        )


class AlizDomainComposition:
    """Own passive domain lifecycles without exposing provider or storage handles."""

    def __init__(self, cognition: LocalCognitionDomain) -> None:
        self._language = LanguageDomain()
        self._cognition = cognition
        self._knowledge = KnowledgeDomain()
        self._memory = MemoryDomain()
        self._learning = LearningDomain()
        self._neural = NeuralRuntime()
        self._external_runtime = DisabledExternalRuntime()
        self._state = AlizDomainState.CREATED
        self._lock = RLock()

    def start(self, *, memory_persistence_available: bool) -> AlizDomainSnapshot:
        with self._lock:
            if self._state is AlizDomainState.READY:
                return self.snapshot
            try:
                self._language.start()
                cognition = self._cognition.start()
                if cognition.state not in {"ready", "degraded"}:
                    raise RuntimeError("Cognition service failed to enter a runtime state.")
                self._knowledge.start()
                self._memory.start(persistence_available=memory_persistence_available)
                self._learning.start()
                self._neural.start()
                self._state = AlizDomainState.READY
                return self.snapshot
            except Exception:
                self._stop_domains()
                self._state = AlizDomainState.STOPPED
                raise

    def stop(self) -> AlizDomainSnapshot:
        with self._lock:
            self._stop_domains()
            self._state = AlizDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> AlizDomainSnapshot:
        with self._lock:
            return AlizDomainSnapshot(
                self._state,
                self._language.snapshot.diagnostic(),
                self._cognition.snapshot.diagnostic(),
                self._knowledge.snapshot.diagnostic(),
                self._memory.snapshot.diagnostic(),
                self._learning.snapshot.diagnostic(),
                self._neural.snapshot.diagnostic(),
                self._external_runtime.snapshot,
            )

    def prepare_language_input(
        self,
        *,
        request_id: str,
        source: str,
        communication_mode: str,
        text: str,
        conversation_id: str | None,
        requested_at: datetime | None = None,
    ) -> LanguagePreparation:
        self._require_ready()
        return self._language.prepare_input(
            request_id=request_id,
            source=source,
            modality=InputModality.from_communication_mode(communication_mode),
            text=text,
            conversation_id=conversation_id,
            requested_at=requested_at,
        )

    def prepare_language_response(
        self, *, request_id: str, text: str, origin: str
    ) -> tuple[ResponsePlan, MeaningDiff]:
        self._require_ready()
        return self._language.prepare_response(request_id=request_id, text=text, origin=origin)

    def respond_with_local_cognition(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> HybridCognitionResult:
        self._require_ready()
        return self._cognition.respond_local(statements, language=language)

    def _require_ready(self) -> None:
        if self._state is not AlizDomainState.READY:
            raise RuntimeError("Alíz domain operations require READY state.")

    def _stop_domains(self) -> None:
        self._learning.stop()
        self._memory.stop()
        self._knowledge.stop()
        self._cognition.stop()
        self._language.stop()
        self._neural.stop()
