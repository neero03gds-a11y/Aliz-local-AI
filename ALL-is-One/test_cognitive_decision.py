import pytest

from Core.cognitive_decision import CognitiveDecisionService, DecisionRecommendationStatus
from Core.option_generation import CognitiveOption, OptionKind


def option(identifier: str) -> CognitiveOption:
    return CognitiveOption(identifier, OptionKind.CANDIDATE, f"option.{identifier}", ("support",), (), True, True)


def test_decision_is_a_non_executable_evidence_labeled_recommendation() -> None:
    candidate = option("safe")
    result = CognitiveDecisionService().recommend(
        decision_id="decision:1", selected_option=candidate, available_options=(candidate,),
        status=DecisionRecommendationStatus.RECOMMENDED, evidence_ids=("e1",),
        value_reference_ids=("value:1",), goal_reference_ids=("goal:1",),
        uncertainty=0.1, reason_keys=("reason.reversible",),
    )
    assert result.selected_option_id == "safe"
    assert result.diagnostic()["execution_enabled"] is False
    assert result.diagnostic()["is_operation_contract"] is False


def test_decision_rejects_missing_option_or_evidence() -> None:
    candidate = option("safe")
    with pytest.raises(ValueError, match="available option"):
        CognitiveDecisionService().recommend(
            decision_id="d", selected_option=candidate, available_options=(),
            status=DecisionRecommendationStatus.RECOMMENDED, evidence_ids=("e",),
            value_reference_ids=(), goal_reference_ids=(), uncertainty=0.2, reason_keys=(),
        )
    with pytest.raises(ValueError, match="requires explicit evidence"):
        CognitiveDecisionService().recommend(
            decision_id="d", selected_option=candidate, available_options=(candidate,),
            status=DecisionRecommendationStatus.RECOMMENDED, evidence_ids=(),
            value_reference_ids=(), goal_reference_ids=(), uncertainty=0.2, reason_keys=(),
        )
