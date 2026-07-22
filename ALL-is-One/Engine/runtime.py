"""Runtime values prepared by the Engine for the future Core."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from typing import Any

from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent

from Engine.config import EngineConfig


@dataclass(frozen=True, slots=True)
class EngineRuntime:
    """The ready-to-use platform environment built by the Engine."""

    config: EngineConfig
    platform: PlatformAdapter
    discovery_snapshot: Mapping[str, Any]

    def subscribe_events(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        """Subscribe through the platform-neutral adapter contract."""
        return self.platform.subscribe_events(handler)
