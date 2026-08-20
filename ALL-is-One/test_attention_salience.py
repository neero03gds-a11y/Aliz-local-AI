import pytest

from Core.attention_salience import AttentionCandidate, AttentionService


def candidate(identifier: str, **values: float) -> AttentionCandidate:
    defaults = dict(relevance=0.5, urgency=0.5, novelty=0.5, goal_relation=0.5, risk=0.5, confidence=1.0)
    defaults.update(values)
    return AttentionCandidate(identifier, "percept", **defaults)


def test_attention_is_deterministic_and_risk_sensitive() -> None:
    service = AttentionService()
    values = (
        candidate("normal", relevance=0.9, risk=0.1),
        candidate("risk", relevance=0.8, risk=1.0),
        candidate("low-confidence", relevance=1.0, risk=1.0, confidence=0.1),
    )

    first = service.prioritize(values, limit=2)
    second = service.prioritize(reversed(values), limit=2)

    assert first.selected == second.selected
    assert first.selected[0].reference_id == "risk"
    assert first.diagnostic()["execution_enabled"] is False


def test_attention_ties_break_by_stable_reference() -> None:
    result = AttentionService().prioritize((candidate("b"), candidate("a")))
    assert tuple(item.reference_id for item in result.selected) == ("a", "b")


def test_attention_rejects_invalid_bounds_and_duplicates() -> None:
    with pytest.raises(ValueError, match="between 0 and 1"):
        candidate("bad", risk=1.1)
    with pytest.raises(ValueError, match="selection limit"):
        AttentionService().prioritize((), limit=0)
    repeated = candidate("same")
    with pytest.raises(ValueError, match="must be unique"):
        AttentionService().prioritize((repeated, repeated))


def test_attention_diagnostic_contains_no_input_payload() -> None:
    snapshot = AttentionService().prioritize((candidate("reference-only"),))
    assert snapshot.diagnostic()["payload_included"] is False
