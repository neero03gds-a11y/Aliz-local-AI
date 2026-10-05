"""Passive Language-domain lifecycle integrated into Core-owned communication."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Language.contracts import (
    InputModality,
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

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "prepared_input_count": self.prepared_input_count,
                "prepared_response_count": self.prepared_response_count,
                "semantic_interpretation_active": self.semantic_interpretation_active,
                "retains_content": self.retains_content,
            }
        )


class LanguageDomain:
    """Create typed transient envelopes without provider calls or interpretation."""

    def __init__(self) -> None:
        self._state = LanguageDomainState.CREATED
        self._prepared_inputs = 0
        self._prepared_responses = 0
        self._lock = RLock()

    def start(self) -> LanguageDomainSnapshot:
        with self._lock:
            if self._state is LanguageDomainState.READY:
                return self.snapshot
            self._prepared_inputs = 0
            self._prepared_responses = 0
            self._state = LanguageDomainState.READY
            return self.snapshot

    def stop(self) -> LanguageDomainSnapshot:
        with self._lock:
            self._state = LanguageDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> LanguageDomainSnapshot:
        with self._lock:
            return LanguageDomainSnapshot(
                self._state, self._prepared_inputs, self._prepared_responses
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

    def _require_ready(self) -> None:
        if self._state is not LanguageDomainState.READY:
            raise RuntimeError("Language domain operations require READY state.")
