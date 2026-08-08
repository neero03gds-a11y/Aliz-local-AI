"""Linux platform adapter and its shared platform-neutral event bus."""

from __future__ import annotations

import platform
from collections.abc import Callable, Iterable

from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent
from Platform.event_bus import EventBus
from Platform.Linux.discovery import LinuxDiscovery
from Platform.monitor import PlatformMonitor


class LinuxAdapter(PlatformAdapter):
    """Coordinate read-only Linux discovery and normalized monitor events.

    L1 intentionally starts without native monitors. Later Linux monitor
    sprints can inject implementations into the same lifecycle and event bus
    without changing the Core-facing contract.
    """

    def __init__(self, *, monitors: Iterable[PlatformMonitor] = ()) -> None:
        self._events = EventBus()
        self._discovery = LinuxDiscovery()
        self._monitors = tuple(monitors)
        self._unsubscribe_monitors = tuple(
            monitor.subscribe(self._events.publish) for monitor in self._monitors
        )

    def discover(self) -> dict:
        return self._discovery.run()

    def subscribe_events(
        self, handler: Callable[[PlatformEvent], None]
    ) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def start_monitor(self) -> None:
        """Start monitors idempotently and roll back this call on failure."""
        started: list[PlatformMonitor] = []
        try:
            for monitor in self._monitors:
                if monitor.is_running():
                    continue
                monitor.start()
                if monitor.is_running():
                    started.append(monitor)
        except Exception:
            for monitor in reversed(started):
                monitor.stop()
            raise

    def stop_monitor(self) -> None:
        """Stop every monitor in reverse order and report cleanup failures."""
        failures: list[Exception] = []
        for monitor in reversed(self._monitors):
            try:
                monitor.stop()
            except Exception as error:
                failures.append(error)
        if failures:
            raise RuntimeError("One or more Linux monitors could not stop cleanly.") from failures[0]

    def is_supported(self) -> bool:
        return platform.system() == "Linux"
