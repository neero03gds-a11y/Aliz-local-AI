import pytest

from Core.significance_weighting import SignificanceSignal, SignificanceWeightingService


def signal(identifier: str, **values: float) -> SignificanceSignal:
    defaults = dict(urgency=0.2, threat=0.2, opportunity=0.2, novelty=0.2, history=0.2, confidence=1.0)
    defaults.update(values)
    return SignificanceSignal(identifier, **defaults)


def test_significance_is_deterministic_and_not_emotion() -> None:
    service = SignificanceWeightingService()
    values = (signal("low"), signal("high", threat=1.0, urgency=1.0))
    assert service.rank(values)[0].reference_id == "high"
    diagnostic = service.diagnostic(reversed(values))
    assert diagnostic["references"] == ("high", "low")
    assert diagnostic["represents_emotion"] is False


def test_significance_rejects_invalid_and_duplicate_signals() -> None:
    with pytest.raises(ValueError, match="between 0 and 1"):
        signal("bad", novelty=-0.1)
    item = signal("same")
    with pytest.raises(ValueError, match="must be unique"):
        SignificanceWeightingService().rank((item, item))
