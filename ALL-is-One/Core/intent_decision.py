"""One inspectable, non-executing preparation result for an intent chain."""

from __future__ import annotations

from dataclasses import dataclass

from Core.canonical_intent import CanonicalIntent
from Core.intent_operation_bridge import IntentOperationDraft
from Core.intent_policy import IntentPolicyAssessment
from Core.intent_resolution import IntentResolution
from Core.intent_review import IntentReview


@dataclass(frozen=True, slots=True)
class IntentDecisionPreparation:
    """The Core's complete pre-decision trace, without a CoreDecision yet.

    The consumer may inspect this result or present its path-free review.  It
    must explicitly call the existing operation proposal route later; this
    object cannot approve, consume an approval or invoke an Integration.
    """

    intent: CanonicalIntent
    resolution: IntentResolution
    policy_assessment: IntentPolicyAssessment
    operation_draft: IntentOperationDraft
    review: IntentReview

    def __post_init__(self) -> None:
        if self.intent.intent_id != self.resolution.intent.intent_id:
            raise ValueError("Intent preparation components must belong to the same canonical intent.")
        if self.review.intent_id != self.intent.intent_id:
            raise ValueError("Intent review must belong to the prepared canonical intent.")
