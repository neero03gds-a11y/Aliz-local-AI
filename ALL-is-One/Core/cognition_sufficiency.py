"""Explicit local answer sufficiency policy for Cognition 20.15."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.cognition_orchestrator import CognitionOrchestrationResult
from Core.response_composition import ResponseSegmentKind


class SufficiencyStatus(StrEnum):
    SUFFICIENT = "sufficient"
    INSUFFICIENT = "insufficient"
    REVIEW_REQUIRED = "review_required"


@dataclass(frozen=True, slots=True)
class CognitionSufficiencyPolicy:
    minimum_fact_confidence: float = 0.7
    minimum_inference_confidence: float = 0.8
    allow_untrusted_as_final: bool = False
    allow_suggestions_as_final: bool = False

    def __post_init__(self) -> None:
        if not 0.0 <= self.minimum_fact_confidence <= 1.0:
            raise ValueError("Fact confidence threshold must be between 0.0 and 1.0.")
        if not 0.0 <= self.minimum_inference_confidence <= 1.0:
            raise ValueError("Inference confidence threshold must be between 0.0 and 1.0.")


@dataclass(frozen=True, slots=True)
class CognitionSufficiencyDecision:
    status: SufficiencyStatus
    reason: str

    @property
    def may_answer_locally(self) -> bool:
        return self.status is SufficiencyStatus.SUFFICIENT


class CognitionSufficiencyService:
    def evaluate(
        self,
        result: CognitionOrchestrationResult,
        *,
        policy: CognitionSufficiencyPolicy,
    ) -> CognitionSufficiencyDecision:
        if result.response is None:
            return CognitionSufficiencyDecision(SufficiencyStatus.INSUFFICIENT, "No local response is available.")
        if not result.is_locally_complete:
            return CognitionSufficiencyDecision(SufficiencyStatus.REVIEW_REQUIRED, "Local reflection is not verified.")
        for segment in result.response.segments:
            if segment.kind is ResponseSegmentKind.FACT and segment.confidence < policy.minimum_fact_confidence:
                return CognitionSufficiencyDecision(SufficiencyStatus.INSUFFICIENT, "A fact is below the configured confidence threshold.")
            if segment.kind is ResponseSegmentKind.INFERENCE and segment.confidence < policy.minimum_inference_confidence:
                return CognitionSufficiencyDecision(SufficiencyStatus.INSUFFICIENT, "An inference is below the configured confidence threshold.")
            if segment.kind is ResponseSegmentKind.UNCERTAINTY and not policy.allow_untrusted_as_final:
                return CognitionSufficiencyDecision(SufficiencyStatus.INSUFFICIENT, "Untrusted content cannot be the final local answer.")
            if segment.kind is ResponseSegmentKind.SUGGESTION and not policy.allow_suggestions_as_final:
                return CognitionSufficiencyDecision(SufficiencyStatus.INSUFFICIENT, "A proposal cannot be the final local answer.")
        return CognitionSufficiencyDecision(SufficiencyStatus.SUFFICIENT, "The local response satisfies the configured policy.")
