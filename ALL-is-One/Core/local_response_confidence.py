"""Pre-response confidence gate for explicitly selected local knowledge."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.cognition_evidence import CognitionStatement, CognitionTruthStatus
from Core.semantic_state import SemanticPredicateStatus, SemanticStateService


class LocalResponseGateStatus(StrEnum):
    LOCAL_ALLOWED = "local_allowed"
    CLARIFICATION_REQUIRED = "clarification_required"
    PROVIDER_ASSISTANCE_ELIGIBLE = "provider_assistance_eligible"


@dataclass(frozen=True, slots=True)
class LocalResponseConfidencePolicy:
    minimum_confidence: float = 0.75

    def __post_init__(self) -> None:
        if not 0.0 <= self.minimum_confidence <= 1.0:
            raise ValueError("Local response confidence must be between 0 and 1.")


@dataclass(frozen=True, slots=True)
class LocalResponseGateDecision:
    status: LocalResponseGateStatus
    reason: str


class LocalResponseConfidenceGate:
    def evaluate(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        subject_id: str,
        required_predicates: tuple[str, ...],
        policy: LocalResponseConfidencePolicy = LocalResponseConfidencePolicy(),
    ) -> LocalResponseGateDecision:
        if not statements or not required_predicates:
            return LocalResponseGateDecision(
                LocalResponseGateStatus.PROVIDER_ASSISTANCE_ELIGIBLE,
                "Required local knowledge is unavailable.",
            )
        state = SemanticStateService().build(subject=subject_id, statements=statements)
        for predicate in required_predicates:
            current = state.predicates.get(predicate)
            if current is None:
                return LocalResponseGateDecision(
                    LocalResponseGateStatus.PROVIDER_ASSISTANCE_ELIGIBLE,
                    "A required predicate is missing.",
                )
            if current.status is SemanticPredicateStatus.CONFLICTED:
                return LocalResponseGateDecision(
                    LocalResponseGateStatus.CLARIFICATION_REQUIRED,
                    "Canonical sources conflict.",
                )
            sourced = tuple(
                assertion
                for assertion in current.assertions
                if assertion.truth_status is CognitionTruthStatus.SOURCED
            )
            if not sourced or max(item.confidence for item in sourced) < policy.minimum_confidence:
                return LocalResponseGateDecision(
                    LocalResponseGateStatus.PROVIDER_ASSISTANCE_ELIGIBLE,
                    "Local confidence is below policy.",
                )
        return LocalResponseGateDecision(
            LocalResponseGateStatus.LOCAL_ALLOWED,
            "Selected canonical sources satisfy local response policy.",
        )
