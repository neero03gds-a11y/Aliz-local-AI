from datetime import datetime, timezone

import pytest

from Core.prediction_simulation import PredictionSimulationService, ScenarioOutcome


NOW = datetime(2026, 8, 20, 12, 0, tzinfo=timezone.utc)


def outcome(identifier: str, likelihood: float = 0.5) -> ScenarioOutcome:
    return ScenarioOutcome(identifier, f"outcome.{identifier}", likelihood, 0.0, ("e1",))


def test_scenario_is_bounded_non_decisional_and_deterministic() -> None:
    service = PredictionSimulationService()
    first = service.build(
        scenario_id="s1",
        world_model_reference="world-1",
        assumption_references=("a1",),
        outcomes=(outcome("b"), outcome("a")),
        uncertainty=0.4,
        created_at=NOW,
    )
    assert tuple(item.outcome_id for item in first.outcomes) == ("a", "b")
    assert first.diagnostic()["is_decision"] is False
    assert first.diagnostic()["is_prediction_fact"] is False
    assert first.diagnostic()["execution_enabled"] is False


def test_scenario_requires_outcome_and_valid_bounds() -> None:
    service = PredictionSimulationService()
    with pytest.raises(ValueError, match="1 to 8"):
        service.build(
            scenario_id="s", world_model_reference="w", assumption_references=(), outcomes=(), uncertainty=0.5, created_at=NOW
        )
    with pytest.raises(ValueError, match="between 0 and 1"):
        outcome("bad", 1.1)


def test_scenario_rejects_duplicate_assumptions_and_outcomes() -> None:
    service = PredictionSimulationService()
    with pytest.raises(ValueError, match="assumptions must be unique"):
        service.build(
            scenario_id="s", world_model_reference="w", assumption_references=("a", "a"), outcomes=(outcome("x"),), uncertainty=0.5, created_at=NOW
        )
    with pytest.raises(ValueError, match="outcome identifiers"):
        service.build(
            scenario_id="s", world_model_reference="w", assumption_references=(), outcomes=(outcome("x"), outcome("x")), uncertainty=0.5, created_at=NOW
        )
