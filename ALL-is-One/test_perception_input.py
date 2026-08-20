from datetime import datetime, timezone

import pytest

from Core.perception_input import (
    PerceptionInputKind,
    PerceptionInputService,
    PerceptionTruthStatus,
)


NOW = datetime(2026, 8, 20, 8, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    ("kind", "status"),
    [
        (PerceptionInputKind.WRITTEN_TEXT, PerceptionTruthStatus.USER_REPORTED),
        (PerceptionInputKind.SPEECH_TRANSCRIPT, PerceptionTruthStatus.USER_REPORTED),
        (PerceptionInputKind.PLATFORM_EVENT, PerceptionTruthStatus.SENSOR_REPORTED),
        (PerceptionInputKind.CORE_FACT, PerceptionTruthStatus.CORE_SOURCED),
    ],
)
def test_perception_preserves_source_and_labels_truth(kind, status) -> None:
    percept = PerceptionInputService().normalize(
        kind=kind,
        source="test-source",
        source_id="source-1",
        payload={"text": "sensitive-input"},
        confidence=0.8,
        observed_at=NOW,
        percept_id="percept-1",
    )

    assert percept.truth_status is status
    assert percept.grants_authority is False
    assert percept.diagnostic()["creates_intent"] is False
    assert percept.diagnostic()["execution_enabled"] is False
    assert "sensitive-input" not in repr(dict(percept.diagnostic()))


def test_perception_rejects_unbounded_or_structured_payload() -> None:
    service = PerceptionInputService()
    with pytest.raises(ValueError, match="text limit"):
        service.normalize(
            kind=PerceptionInputKind.WRITTEN_TEXT,
            source="ui",
            source_id="turn-1",
            payload={"text": "x" * 16_385},
            confidence=1.0,
            observed_at=NOW,
        )
    with pytest.raises(ValueError, match="must be scalar"):
        service.normalize(
            kind=PerceptionInputKind.PLATFORM_EVENT,
            source="adapter",
            source_id="event-1",
            payload={"items": ["one"]},
            confidence=1.0,
            observed_at=NOW,
        )


def test_perception_rejects_invalid_confidence_and_naive_time() -> None:
    service = PerceptionInputService()
    with pytest.raises(ValueError, match="between 0 and 1"):
        service.normalize(
            kind=PerceptionInputKind.CORE_FACT,
            source="core",
            source_id="fact-1",
            payload={"state": "ready"},
            confidence=1.1,
            observed_at=NOW,
        )
    with pytest.raises(ValueError, match="timezone-aware"):
        service.normalize(
            kind=PerceptionInputKind.CORE_FACT,
            source="core",
            source_id="fact-1",
            payload={"state": "ready"},
            confidence=1.0,
            observed_at=datetime(2026, 8, 20, 8, 0),
        )
