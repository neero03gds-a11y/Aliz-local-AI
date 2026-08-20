"""Non-authoritative value evaluation for COGNITION 20.40."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class ValueCriterionKind(StrEnum):
    CONSTITUTION = "constitution"
    OWNER_VALUE = "owner_value"
    HARM_AVOIDANCE = "harm_avoidance"
    REVERSIBILITY = "reversibility"
    USER_AUTONOMY = "user_autonomy"


@dataclass(frozen=True, slots=True)
class ValueAssessment:
    criterion: ValueCriterionKind
    criterion_reference: str
    alignment: float
    confidence: float
    evidence_ids: tuple[str, ...]
    critical: bool = False

    def __post_init__(self) -> None:
        if not self.criterion_reference.strip():
            raise ValueError("Value assessments require a criterion reference.")
        if not -1.0 <= self.alignment <= 1.0 or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Value assessment alignment/confidence is outside its range.")
        if not self.evidence_ids or len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Value assessments require unique evidence references.")
        if self.criterion is ValueCriterionKind.CONSTITUTION and not self.criterion_reference.startswith("constitution:"):
            raise ValueError("Constitution assessment requires a Constitution reference.")


@dataclass(frozen=True, slots=True)
class ValueEvaluation:
    assessments: tuple[ValueAssessment, ...]
    weighted_alignment: float
    critical_conflict: bool

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "assessment_count": len(self.assessments),
                "criteria": tuple(item.criterion.value for item in self.assessments),
                "weighted_alignment": self.weighted_alignment,
                "critical_conflict": self.critical_conflict,
                "is_policy_decision": False,
                "execution_enabled": False,
            }
        )


class ValueEvaluationService:
    MAX_ASSESSMENTS = 16

    def evaluate(self, assessments: Iterable[ValueAssessment]) -> ValueEvaluation:
        values = tuple(assessments)
        if not values or len(values) > self.MAX_ASSESSMENTS:
            raise ValueError("Value evaluation requires 1 to 16 assessments.")
        numerator = sum(item.alignment * item.confidence for item in values)
        denominator = sum(item.confidence for item in values)
        alignment = round(numerator / denominator, 6) if denominator else 0.0
        conflict = any(item.critical and item.alignment < 0 for item in values)
        return ValueEvaluation(values, alignment, conflict)
