"""Read-only Dashboard projection for Core intent review and approval outcome."""

from __future__ import annotations

from typing import Mapping

from Core.approval_outcome import ApprovalOutcome
from Core.intent_review import IntentReview


def describe_dashboard_intent(review: IntentReview, outcome: ApprovalOutcome | None = None) -> Mapping[str, object]:
    """Return a JSON-safe, path-free Dashboard read model with no action handle."""
    return {
        "schema": "dashboard_intent.v1",
        "intent_id": review.intent_id,
        "review_state": review.status.value,
        "target_options": review.target_options,
        "operation_kind": review.operation_kind,
        "policy_level": review.policy_level,
        "action_id": review.action_id,
        "reason": review.reason,
        "approval": None if outcome is None else {"state": outcome.state, "reason": outcome.reason},
    }
