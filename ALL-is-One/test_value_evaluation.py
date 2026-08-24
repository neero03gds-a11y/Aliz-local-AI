import pytest

from Core.value_evaluation import ValueAssessment, ValueCriterionKind, ValueEvaluationService


def assessment(kind: ValueCriterionKind, alignment: float, *, critical=False) -> ValueAssessment:
    reference = "constitution:root" if kind is ValueCriterionKind.CONSTITUTION else f"value:{kind.value}"
    return ValueAssessment(kind, reference, alignment, 1.0, (f"e-{kind.value}",), critical)


def test_value_evaluation_is_explanatory_not_policy() -> None:
    result = ValueEvaluationService().evaluate((assessment(ValueCriterionKind.USER_AUTONOMY, 1.0), assessment(ValueCriterionKind.REVERSIBILITY, 0.0)))
    assert result.weighted_alignment == 0.5
    assert result.diagnostic()["is_policy_decision"] is False
    assert result.diagnostic()["execution_enabled"] is False


def test_critical_negative_assessment_is_preserved() -> None:
    result = ValueEvaluationService().evaluate((assessment(ValueCriterionKind.HARM_AVOIDANCE, -0.5, critical=True),))
    assert result.critical_conflict is True


def test_constitution_assessment_requires_exact_reference() -> None:
    with pytest.raises(ValueError, match="Constitution reference"):
        ValueAssessment(ValueCriterionKind.CONSTITUTION, "other", 1.0, 1.0, ("e",))


def test_value_evaluation_requires_bounded_nonempty_input() -> None:
    with pytest.raises(ValueError, match="1 to 16"):
        ValueEvaluationService().evaluate(())
