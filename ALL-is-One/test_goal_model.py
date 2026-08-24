import pytest

from Core.goal_model import CognitiveGoal, GoalAuthority, GoalModelService, GoalStatus


def goal(identifier: str, authority=GoalAuthority.OWNER) -> CognitiveGoal:
    reference = "constitution:integrity" if authority is GoalAuthority.SYSTEM_INTEGRITY else "owner:goal-1"
    return CognitiveGoal(identifier, f"goal.{identifier}", authority, GoalStatus.ACTIVE, 0.8, (f"e-{identifier}",), reference)


def test_goal_model_only_accepts_owner_or_integrity_authority() -> None:
    snapshot = GoalModelService().build((goal("owner"), goal("integrity", GoalAuthority.SYSTEM_INTEGRITY)))
    assert snapshot.diagnostic()["self_generated_authority"] is False
    assert snapshot.diagnostic()["execution_enabled"] is False


def test_integrity_goal_requires_constitution_reference() -> None:
    with pytest.raises(ValueError, match="Constitution reference"):
        CognitiveGoal("g", "goal.g", GoalAuthority.SYSTEM_INTEGRITY, GoalStatus.ACTIVE, 1.0, ("e",), "core:invented")


def test_goal_conflicts_require_known_distinct_goals() -> None:
    with pytest.raises(ValueError, match="distinct known goals"):
        GoalModelService().build((goal("one"),), conflict_pairs=(("one", "missing"),))


def test_goal_model_is_bounded() -> None:
    with pytest.raises(ValueError, match="Goal limit"):
        GoalModelService().build(tuple(goal(str(value)) for value in range(17)))
