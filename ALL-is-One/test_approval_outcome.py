from Core.approval_outcome import ApprovalOutcomeService
from Core.decision import ApprovalStatus, CoreDecision, DecisionStatus, RiskLevel


def test_approval_outcome_maps_reviewable_decision_states() -> None:
    decision = CoreDecision("r", DecisionStatus.APPROVAL_REQUIRED, "Needs approval", RiskLevel.LOW, ApprovalStatus.REQUIRED, ())
    outcome = ApprovalOutcomeService().from_decision(decision)
    assert outcome.state == "approval_required"
