"""Expected-versus-actual outcome evaluation for COGNITION 20.46."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class OutcomeEvaluationState(StrEnum):
    SUCCESS = "success"
    PARTIAL = "partial"
    UNEXPECTED = "unexpected"
    FAILURE = "failure"
    HARMFUL = "harmful"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class OutcomeEvaluation:
    evaluation_id: str
    action_reference: str
    expected_reference_ids: tuple[str, ...]
    actual_evidence_ids: tuple[str, ...]
    state: OutcomeEvaluationState
    confidence: float
    owner_feedback_reference: str | None = None

    def __post_init__(self) -> None:
        if not self.evaluation_id.strip() or not self.action_reference.strip():
            raise ValueError("Outcome evaluation requires identifiers.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Outcome confidence must be between 0 and 1.")
        if len(set(self.expected_reference_ids)) != len(self.expected_reference_ids) or len(set(self.actual_evidence_ids)) != len(self.actual_evidence_ids):
            raise ValueError("Outcome references must be unique.")
        if self.state is not OutcomeEvaluationState.UNKNOWN and not self.actual_evidence_ids:
            raise ValueError("A known outcome state requires actual evidence.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "evaluation_id": self.evaluation_id,
            "state": self.state.value,
            "expected_count": len(self.expected_reference_ids),
            "actual_evidence_count": len(self.actual_evidence_ids),
            "confidence": self.confidence,
            "owner_feedback_present": self.owner_feedback_reference is not None,
            "created_learning": False,
            "canonical_write": False,
        })


class OutcomeEvaluationService:
    def evaluate(self, evaluation: OutcomeEvaluation) -> OutcomeEvaluation:
        return evaluation
