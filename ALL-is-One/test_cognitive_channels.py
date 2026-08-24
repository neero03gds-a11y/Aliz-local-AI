from datetime import datetime, timezone

import pytest

from Core.cognitive_channels import (
    CognitiveChannel,
    CognitiveChannelReference,
    CognitiveChannelService,
)


NOW = datetime(2026, 8, 20, 10, 0, tzinfo=timezone.utc)


def reference(channel: CognitiveChannel, identifier: str) -> CognitiveChannelReference:
    return CognitiveChannelReference(channel, identifier, "test", 0.9, NOW)


def test_channel_snapshot_keeps_parallel_channels_separate() -> None:
    snapshot = CognitiveChannelService().build(
        (reference(CognitiveChannel.WORKING, "same"), reference(CognitiveChannel.SEMANTIC, "same")),
        created_at=NOW,
    )

    assert len(snapshot.channel(CognitiveChannel.WORKING)) == 1
    assert len(snapshot.channel(CognitiveChannel.SEMANTIC)) == 1
    assert snapshot.diagnostic()["channel_counts"]["episodic"] == 0
    assert snapshot.diagnostic()["execution_enabled"] is False


def test_channel_snapshot_rejects_duplicate_reference_in_same_channel() -> None:
    item = reference(CognitiveChannel.SELF, "self-1")
    with pytest.raises(ValueError, match="unique per channel"):
        CognitiveChannelService().build((item, item), created_at=NOW)


def test_channel_snapshot_is_bounded_and_timezone_aware() -> None:
    with pytest.raises(ValueError, match="reference limit"):
        CognitiveChannelService().build(
            tuple(reference(CognitiveChannel.SYSTEM_STATE, str(value)) for value in range(65)),
            created_at=NOW,
        )
    with pytest.raises(ValueError, match="timezone-aware"):
        CognitiveChannelService().build((), created_at=datetime(2026, 8, 20, 10, 0))
