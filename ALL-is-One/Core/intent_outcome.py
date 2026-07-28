"""Surface-neutral final state for an intent preparation or later decision."""

from __future__ import annotations

from dataclasses import dataclass

from Core.intent_review import IntentReview


@dataclass(frozen=True, slots=True)
class IntentDecisionOutcome:
    """A path-free outcome for any future Interaction adapter."""

    intent_id: str
    state: str
    human_reason: str
    action_id: str | None


class IntentDecisionOutcomeService:
    def from_review(self, review: IntentReview) -> IntentDecisionOutcome:
        return IntentDecisionOutcome(review.intent_id, review.status.value, review.reason, review.action_id)
