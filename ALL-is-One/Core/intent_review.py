"""Surface-neutral, path-free review data for an intent decision chain."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.intent_operation_bridge import IntentOperationDraft, IntentOperationBridgeStatus
from Core.intent_policy import IntentPolicyAssessment
from Core.intent_resolution import IntentResolution, IntentResolutionStatus


class IntentReviewStatus(StrEnum):
    NOT_ACTIONABLE = "not_actionable"
    NOT_FOUND = "not_found"
    SELECTION_REQUIRED = "selection_required"
    NOT_READY = "not_ready"
    READY_FOR_PROPOSAL = "ready_for_proposal"


@dataclass(frozen=True, slots=True)
class IntentReview:
    """A UI-neutral description; it intentionally contains no local reference."""

    intent_id: str
    status: IntentReviewStatus
    target_options: tuple[dict[str, str | None], ...]
    operation_kind: str | None
    policy_level: str | None
    action_id: str | None
    reason: str


class IntentReviewService:
    """Derive a human-surface contract without making a user-interface decision."""

    def build(
        self, resolution: IntentResolution, assessment: IntentPolicyAssessment, draft: IntentOperationDraft
    ) -> IntentReview:
        status = self._status(resolution, draft)
        return IntentReview(
            resolution.intent.intent_id,
            status,
            tuple(candidate.describe() for candidate in resolution.candidates),
            assessment.operation_kind.value if assessment.operation_kind else None,
            assessment.policy_level.value if assessment.policy_level else None,
            draft.request.action if draft.request else None,
            draft.reason,
        )

    @staticmethod
    def _status(resolution: IntentResolution, draft: IntentOperationDraft) -> IntentReviewStatus:
        if resolution.status is IntentResolutionStatus.NOT_ACTIONABLE:
            return IntentReviewStatus.NOT_ACTIONABLE
        if resolution.status is IntentResolutionStatus.NOT_FOUND:
            return IntentReviewStatus.NOT_FOUND
        if resolution.status is IntentResolutionStatus.AMBIGUOUS:
            return IntentReviewStatus.SELECTION_REQUIRED
        if draft.status is IntentOperationBridgeStatus.READY_FOR_PROPOSAL:
            return IntentReviewStatus.READY_FOR_PROPOSAL
        return IntentReviewStatus.NOT_READY
