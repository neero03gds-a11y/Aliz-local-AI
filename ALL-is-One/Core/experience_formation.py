"""Noncanonical experience candidate formation for COGNITION 20.47."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType

from Core.outcome_evaluation import OutcomeEvaluation


class ExperienceCandidateState(StrEnum):
    OBSERVED = "observed"
    OWNER_CONFIRMED = "owner_confirmed"
    CONFLICTED = "conflicted"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"


@dataclass(frozen=True, slots=True)
class ExperienceCandidate:
    candidate_id: str
    event_reference: str
    outcome_evaluation_id: str
    consequence_reference_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    state: ExperienceCandidateState
    confidence: float
    formed_at: datetime

    def __post_init__(self) -> None:
        if not self.candidate_id.strip() or not self.event_reference.strip() or not self.outcome_evaluation_id.strip():
            raise ValueError("Experience candidates require identifiers.")
        if self.formed_at.tzinfo is None or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Experience time and confidence must be valid.")
        if len(set(self.evidence_ids)) != len(self.evidence_ids) or len(set(self.consequence_reference_ids)) != len(self.consequence_reference_ids):
            raise ValueError("Experience references must be unique.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "candidate_id": self.candidate_id,
            "state": self.state.value,
            "evidence_count": len(self.evidence_ids),
            "consequence_count": len(self.consequence_reference_ids),
            "confidence": self.confidence,
            "is_canonical": False,
            "automatic_learning": False,
        })


class ExperienceFormationService:
    def form(
        self,
        *,
        candidate_id: str,
        event_reference: str,
        outcome: OutcomeEvaluation,
        consequence_reference_ids: tuple[str, ...],
        formed_at: datetime,
    ) -> ExperienceCandidate:
        if not outcome.actual_evidence_ids:
            state = ExperienceCandidateState.INSUFFICIENT_EVIDENCE
        elif outcome.owner_feedback_reference:
            state = ExperienceCandidateState.OWNER_CONFIRMED
        else:
            state = ExperienceCandidateState.OBSERVED
        return ExperienceCandidate(
            candidate_id, event_reference, outcome.evaluation_id,
            consequence_reference_ids, outcome.actual_evidence_ids,
            state, outcome.confidence, formed_at,
        )
