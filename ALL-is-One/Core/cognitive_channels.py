"""Bounded cognition channel snapshot for COGNITION 20.34."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType


class CognitiveChannel(StrEnum):
    WORKING = "working"
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    RELATIONSHIP = "relationship"
    SELF = "self"
    PROCEDURAL = "procedural"
    SOCIAL = "social"
    SYSTEM_STATE = "system_state"


@dataclass(frozen=True, slots=True)
class CognitiveChannelReference:
    channel: CognitiveChannel
    reference_id: str
    source: str
    confidence: float
    observed_at: datetime

    def __post_init__(self) -> None:
        if not self.reference_id.strip() or not self.source.strip():
            raise ValueError("Cognitive channel references require identity and source.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Cognitive channel confidence must be between 0 and 1.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Cognitive channel observation time must be timezone-aware.")


@dataclass(frozen=True, slots=True)
class CognitiveChannelSnapshot:
    references: tuple[CognitiveChannelReference, ...]
    created_at: datetime

    MAX_REFERENCES = 64

    def __post_init__(self) -> None:
        if self.created_at.tzinfo is None:
            raise ValueError("Cognitive channel snapshot time must be timezone-aware.")
        if len(self.references) > self.MAX_REFERENCES:
            raise ValueError("Cognitive channel reference limit exceeded.")
        keys = tuple((item.channel, item.reference_id) for item in self.references)
        if len(set(keys)) != len(keys):
            raise ValueError("Cognitive channel references must be unique per channel.")

    def channel(self, channel: CognitiveChannel) -> tuple[CognitiveChannelReference, ...]:
        return tuple(item for item in self.references if item.channel is channel)

    def diagnostic(self) -> Mapping[str, object]:
        counts = {channel.value: len(self.channel(channel)) for channel in CognitiveChannel}
        return MappingProxyType(
            {
                "reference_count": len(self.references),
                "channel_counts": MappingProxyType(counts),
                "created_at": self.created_at.isoformat(),
                "payload_included": False,
                "canonical": False,
                "execution_enabled": False,
            }
        )


class CognitiveChannelService:
    def build(
        self,
        references: Iterable[CognitiveChannelReference],
        *,
        created_at: datetime,
    ) -> CognitiveChannelSnapshot:
        return CognitiveChannelSnapshot(tuple(references), created_at)
