"""Non-executable decision recommendation for COGNITION 20.43."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.option_generation import CognitiveOption


class DecisionRecommendationStatus(StrEnum):
    RECOMMENDED = "recommended"
    CLARIFICATION_REQUIRED = "clarification_required"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    CONFLICTED = "conflicted"


@dataclass(frozen=True, slots=True)
class CognitiveDecisionRecommendation:
    decision_id: str
    selected_option_id: str
    status: DecisionRecommendationStatus
    evidence_ids: tuple[str, ...]
    value_reference_ids: tuple[str, ...]
    goal_reference_ids: tuple[str, ...]
    uncertainty: float
    reason_keys: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.decision_id.strip() or not self.selected_option_id.strip():
            raise ValueError("Decision recommendations require identifiers.")
        if not 0.0 <= self.uncertainty <= 1.0:
            raise ValueError("Decision uncertainty must be between 0 and 1.")
        for values in (self.evidence_ids, self.value_reference_ids, self.goal_reference_ids, self.reason_keys):
            if len(set(values)) != len(values):
                raise ValueError("Decision references must be unique.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "decision_id": self.decision_id,
            "selected_option_id": self.selected_option_id,
            "status": self.status.value,
            "evidence_count": len(self.evidence_ids),
            "uncertainty": self.uncertainty,
            "is_operation_contract": False,
            "policy_reviewed": False,
            "execution_enabled": False,
        })


class CognitiveDecisionService:
    def recommend(
        self,
        *,
        decision_id: str,
        selected_option: CognitiveOption,
        available_options: Iterable[CognitiveOption],
        status: DecisionRecommendationStatus,
        evidence_ids: tuple[str, ...],
        value_reference_ids: tuple[str, ...],
        goal_reference_ids: tuple[str, ...],
        uncertainty: float,
        reason_keys: tuple[str, ...],
    ) -> CognitiveDecisionRecommendation:
        options = tuple(available_options)
        if selected_option.option_id not in {item.option_id for item in options}:
            raise ValueError("The selected option must be present in the available option set.")
        if status is DecisionRecommendationStatus.RECOMMENDED and not evidence_ids:
            raise ValueError("A recommendation requires explicit evidence.")
        return CognitiveDecisionRecommendation(
            decision_id, selected_option.option_id, status, evidence_ids,
            value_reference_ids, goal_reference_ids, uncertainty, reason_keys,
        )
