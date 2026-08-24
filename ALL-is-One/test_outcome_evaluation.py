import pytest

from Core.outcome_evaluation import OutcomeEvaluation, OutcomeEvaluationService, OutcomeEvaluationState


def test_outcome_evaluation_preserves_expected_actual_and_owner_feedback() -> None:
    evaluation = OutcomeEvaluation(
        "eval:1", "action:1", ("expected:open",), ("evidence:window",),
        OutcomeEvaluationState.SUCCESS, 0.9, "owner:feedback:1",
    )
    result = OutcomeEvaluationService().evaluate(evaluation)
    assert result.state is OutcomeEvaluationState.SUCCESS
    assert result.diagnostic()["owner_feedback_present"] is True
    assert result.diagnostic()["canonical_write"] is False


def test_known_outcome_requires_actual_evidence() -> None:
    with pytest.raises(ValueError, match="requires actual evidence"):
        OutcomeEvaluation("e", "a", (), (), OutcomeEvaluationState.FAILURE, 0.5)
    unknown = OutcomeEvaluation("e", "a", (), (), OutcomeEvaluationState.UNKNOWN, 0.0)
    assert unknown.diagnostic()["created_learning"] is False
