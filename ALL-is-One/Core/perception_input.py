"""Origin-labelled bounded input normalization for COGNITION 20.32.

Percepts are inputs to cognition, not facts, approvals, intents or operations.
The service preserves the supplied source and performs no language inference.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType
from uuid import uuid4


class PerceptionInputKind(StrEnum):
    WRITTEN_TEXT = "written_text"
    SPEECH_TRANSCRIPT = "speech_transcript"
    PLATFORM_EVENT = "platform_event"
    CORE_FACT = "core_fact"


class PerceptionTruthStatus(StrEnum):
    USER_REPORTED = "user_reported"
    SENSOR_REPORTED = "sensor_reported"
    CORE_SOURCED = "core_sourced"


_STATUS_BY_KIND = {
    PerceptionInputKind.WRITTEN_TEXT: PerceptionTruthStatus.USER_REPORTED,
    PerceptionInputKind.SPEECH_TRANSCRIPT: PerceptionTruthStatus.USER_REPORTED,
    PerceptionInputKind.PLATFORM_EVENT: PerceptionTruthStatus.SENSOR_REPORTED,
    PerceptionInputKind.CORE_FACT: PerceptionTruthStatus.CORE_SOURCED,
}


@dataclass(frozen=True, slots=True)
class Percept:
    kind: PerceptionInputKind
    truth_status: PerceptionTruthStatus
    source: str
    source_id: str
    payload: Mapping[str, str | int | float | bool]
    confidence: float
    observed_at: datetime
    percept_id: str

    MAX_FIELDS = 16
    MAX_TEXT_CHARS = 16_384

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.source, self.source_id, self.percept_id)):
            raise ValueError("Percepts require source and stable identifiers.")
        if self.truth_status is not _STATUS_BY_KIND[self.kind]:
            raise ValueError(f"{self.kind.value} requires { _STATUS_BY_KIND[self.kind].value } status.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Percept confidence must be between 0 and 1.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Percept observation time must be timezone-aware.")
        if not self.payload or len(self.payload) > self.MAX_FIELDS:
            raise ValueError("Percept payload must contain 1 to 16 fields.")
        total_text = 0
        for key, value in self.payload.items():
            if not isinstance(key, str) or not key.strip():
                raise ValueError("Percept payload keys cannot be blank.")
            if not isinstance(value, (str, int, float, bool)):
                raise ValueError("Percept payload values must be scalar.")
            if isinstance(value, str):
                if not value.strip():
                    raise ValueError("Percept string values cannot be blank.")
                total_text += len(value)
        if total_text > self.MAX_TEXT_CHARS:
            raise ValueError("Percept text limit exceeded.")
        object.__setattr__(self, "payload", MappingProxyType(dict(self.payload)))

    @property
    def grants_authority(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "percept_id": self.percept_id,
                "kind": self.kind.value,
                "truth_status": self.truth_status.value,
                "source": self.source,
                "source_id": self.source_id,
                "confidence": self.confidence,
                "payload_keys": tuple(sorted(self.payload)),
                "observed_at": self.observed_at.isoformat(),
                "grants_authority": False,
                "creates_intent": False,
                "execution_enabled": False,
            }
        )


class PerceptionInputService:
    def normalize(
        self,
        *,
        kind: PerceptionInputKind,
        source: str,
        source_id: str,
        payload: Mapping[str, str | int | float | bool],
        confidence: float,
        observed_at: datetime,
        percept_id: str | None = None,
    ) -> Percept:
        return Percept(
            kind=kind,
            truth_status=_STATUS_BY_KIND[kind],
            source=source,
            source_id=source_id,
            payload=payload,
            confidence=confidence,
            observed_at=observed_at,
            percept_id=percept_id or str(uuid4()),
        )
