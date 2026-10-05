"""Immutable candidate contracts between language senses and concepts."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4

from Knowledge.Language.contracts import SenseReference


@dataclass(frozen=True, slots=True)
class ConceptReference:
    concept_id: str
    version: str

    def __post_init__(self) -> None:
        if not self.concept_id.strip() or not self.version.strip():
            raise ValueError("Concept references require id and version.")


@dataclass(frozen=True, slots=True)
class LanguageConceptLinkCandidate:
    """A proposed link only; it is never canonical or a storage command."""

    sense: SenseReference
    concept: ConceptReference
    provenance_reference: str
    confidence: float | None = None
    candidate_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    canonical: bool = False

    def __post_init__(self) -> None:
        if not self.provenance_reference.strip() or not self.candidate_id.strip():
            raise ValueError("Concept-link candidates require provenance.")
        if not isinstance(self.sense, SenseReference) or not isinstance(self.concept, ConceptReference):
            raise ValueError("Concept-link candidates require typed references.")
        if self.confidence is not None and (
            isinstance(self.confidence, bool) or not isinstance(self.confidence, (int, float))
            or not 0.0 <= self.confidence <= 1.0
        ):
            raise ValueError("Concept-link confidence must be between 0 and 1.")
        if self.created_at.tzinfo is None or self.canonical is not False:
            raise ValueError("Concept-link candidates must remain non-canonical and timestamped.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "candidate_id": self.candidate_id,
                "language_tag": self.sense.lexeme.language_tag,
                "sense_id": self.sense.sense_id,
                "concept_id": self.concept.concept_id,
                "concept_version": self.concept.version,
                "confidence": self.confidence,
                "confidence_calibrated": False,
                "canonical": False,
                "review_required": True,
            }
        )
