"""Linux platform adapter and its shared platform-neutral event bus."""

from __future__ import annotations

import platform
from collections.abc import Callable, Iterable

from Platform.adapter import PlatformAdapter
from Platform.event import PlatformEvent
from Platform.event_bus import EventBus
from Platform.Linux.discovery import LinuxDiscovery
from Platform.Linux.inotify_monitor import ollama_model_monitor, ollama_service_monitor
from Platform.Linux.network_monitor import LinuxNetworkMonitor
from Platform.Linux.process_monitor import LinuxProcessMonitor
from Platform.Linux.sleep_monitor import LinuxSleepMonitor
from Platform.Linux.snapshot_monitor import LinuxSnapshotMonitor, thermal_event, thermal_snapshot
from Platform.Linux.uevent_monitor import LinuxUEventMonitor
from Platform.monitor import PlatformMonitor


class LinuxAdapter(PlatformAdapter):
    """Coordinate read-only Linux discovery and normalized monitor events.

    The first native pair observes user-visible X11 applications and kernel
    route-netlink changes. Tests may inject monitors without changing the
    Core-facing lifecycle or event contract.
    """

    def __init__(self, *, monitors: Iterable[PlatformMonitor] | None = None) -> None:
        self._events = EventBus()
        self._discovery = LinuxDiscovery()
        self._process_monitor = LinuxProcessMonitor()
        self._network_monitor = LinuxNetworkMonitor()
        self._uevent_monitor = LinuxUEventMonitor()
        self._sleep_monitor = LinuxSleepMonitor()
        self._thermal_monitor = LinuxSnapshotMonitor(thermal_snapshot, thermal_event)
        self._service_monitor = ollama_service_monitor()
        self._ai_monitor = ollama_model_monitor()
        self._monitors = (
            tuple(monitors)
            if monitors is not None
            else (
                self._process_monitor,
                self._network_monitor,
                self._uevent_monitor,
                self._sleep_monitor,
                self._thermal_monitor,
                self._service_monitor,
                self._ai_monitor,
            )
        )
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
