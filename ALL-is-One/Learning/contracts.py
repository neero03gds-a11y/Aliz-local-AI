"""Source-bound learning candidates that always require review."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class LearningCandidateEnvelope:
    subject_id: str
    predicate: str
    value: str
    source_reference: str
    provenance_reference: str
    candidate_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    review_required: bool = True
    canonical: bool = False

    def __post_init__(self) -> None:
        values = (
            self.subject_id,
            self.predicate,
            self.value,
            self.source_reference,
            self.provenance_reference,
            self.candidate_id,
        )
        if any(not value.strip() for value in values):
            raise ValueError("Learning candidates require typed content, source and provenance.")
        if self.created_at.tzinfo is None or self.review_required is not True or self.canonical is not False:
            raise ValueError("Learning candidates must remain review-gated and non-canonical.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "candidate_id": self.candidate_id,
                "subject_id": self.subject_id,
                "predicate": self.predicate,
                "source_reference": self.source_reference,
                "provenance_reference": self.provenance_reference,
                "review_required": True,
                "canonical": False,
            }
        )
