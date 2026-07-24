"""Windows platform adapter and its shared platform-neutral event bus."""

from __future__ import annotations

import platform
from collections.abc import Callable

from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent
from Platform.event_bus import EventBus
from Platform.Windows.discovery import WindowsDiscovery


class WindowsAdapter(PlatformAdapter):
    """Windows boundary for Core.

    Native Windows monitors are intentionally added only as they are
    implemented.  Their normalized ``PlatformEvent`` values must be published
    through ``_events``; this keeps the Core contract identical to macOS.
    """

    def __init__(self) -> None:
        self._events = EventBus()
        self._discovery = WindowsDiscovery()
        self._monitoring = False

    def discover(self) -> dict:
        return self._discovery.run()

    def subscribe_events(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def start_monitor(self) -> None:
        """Mark the adapter ready for native monitors as they become available."""
        self._monitoring = True

    def stop_monitor(self) -> None:
        """Stop the adapter lifecycle; current Windows monitor set is empty."""
        self._monitoring = False

    def is_supported(self) -> bool:
        return platform.system() == "Windows"
