"""Side-effect-free cognitive recommendation audit for COGNITION 20.44."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.cognitive_decision import CognitiveDecisionRecommendation


class MetacognitiveIssue(StrEnum):
    MISSING_EVIDENCE = "missing_evidence"
    HIGH_UNCERTAINTY = "high_uncertainty"
    MISSING_GOAL = "missing_goal"
    MISSING_VALUE_REVIEW = "missing_value_review"
    PROVIDER_ONLY_EVIDENCE = "provider_only_evidence"
    AUTHORITY_BOUNDARY = "authority_boundary"


@dataclass(frozen=True, slots=True)
class MetacognitiveReview:
    recommendation_id: str
    issues: tuple[MetacognitiveIssue, ...]
    alternative_option_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.recommendation_id.strip():
            raise ValueError("Metacognitive review requires recommendation identity.")
        if len(set(self.issues)) != len(self.issues) or len(set(self.alternative_option_ids)) != len(self.alternative_option_ids):
            raise ValueError("Metacognitive issues and alternatives must be unique.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "recommendation_id": self.recommendation_id,
            "issue_kinds": tuple(item.value for item in self.issues),
            "alternative_count": len(self.alternative_option_ids),
            "changed_recommendation": False,
            "execution_enabled": False,
        })


class MetacognitionExpansionService:
    def inspect(
        self,
        recommendation: CognitiveDecisionRecommendation,
        *,
        alternative_option_ids: tuple[str, ...],
        provider_only_evidence: bool = False,
        authority_boundary_detected: bool = False,
    ) -> MetacognitiveReview:
        issues: list[MetacognitiveIssue] = []
        if not recommendation.evidence_ids:
            issues.append(MetacognitiveIssue.MISSING_EVIDENCE)
        if recommendation.uncertainty >= 0.5:
            issues.append(MetacognitiveIssue.HIGH_UNCERTAINTY)
        if not recommendation.goal_reference_ids:
            issues.append(MetacognitiveIssue.MISSING_GOAL)
        if not recommendation.value_reference_ids:
            issues.append(MetacognitiveIssue.MISSING_VALUE_REVIEW)
        if provider_only_evidence:
            issues.append(MetacognitiveIssue.PROVIDER_ONLY_EVIDENCE)
        if authority_boundary_detected:
            issues.append(MetacognitiveIssue.AUTHORITY_BOUNDARY)
        return MetacognitiveReview(recommendation.decision_id, tuple(issues), alternative_option_ids)
