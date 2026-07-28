"""Path-free approval-state contract for future Interaction surfaces."""

from __future__ import annotations

from dataclasses import dataclass

from Core.decision import CoreDecision, DecisionStatus


@dataclass(frozen=True, slots=True)
class ApprovalOutcome:
    request_id: str
    state: str
    reason: str


class ApprovalOutcomeService:
    _STATES = {
        DecisionStatus.PROPOSED: "proposal_ready",
        DecisionStatus.APPROVAL_REQUIRED: "approval_required",
        DecisionStatus.REJECTED: "rejected",
        DecisionStatus.NOT_AUTHORIZED: "rejected",
    }

    def from_decision(self, decision: CoreDecision) -> ApprovalOutcome:
        return ApprovalOutcome(decision.request_id, self._STATES.get(decision.status, "not_executable"), decision.reason)
