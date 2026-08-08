"""Bounded, read-only Linux state snapshot monitor."""

from __future__ import annotations

import platform
from collections.abc import Callable
from threading import Event, RLock, Thread
from typing import Any

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class LinuxSnapshotMonitor(PlatformMonitor):
    """Publish changed snapshots at a documented bounded interval."""

    def __init__(self, snapshot: Callable[[], Any], event_factory: Callable[[Any], PlatformEvent], *, interval: float = 5.0) -> None:
        if interval <= 0:
            raise ValueError("Snapshot interval must be positive.")
        self._snapshot, self._event_factory, self._interval = snapshot, event_factory, interval
        self._events = EventBus()
        self._lock = RLock()
        self._stop = Event()
        self._thread: Thread | None = None

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._thread is not None and self._thread.is_alive()

    def start(self) -> None:
        if platform.system() != "Linux":
            raise RuntimeError("LinuxSnapshotMonitor can run only on Linux.")
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                return
            self._stop.clear()
            self._thread = Thread(target=self._run, name="ALL-is Linux bounded snapshot monitor", daemon=True)
            self._thread.start()

    def stop(self) -> None:
        with self._lock:
            thread = self._thread
            if thread is None:
                return
            self._stop.set()
        thread.join(timeout=max(5.0, self._interval + 1.0))
        if thread.is_alive():
            raise RuntimeError("The Linux snapshot monitor did not stop cleanly.")
        with self._lock:
            self._thread = None

    def _run(self) -> None:
        previous = self._snapshot()
        while not self._stop.wait(self._interval):
            current = self._snapshot()
            if current != previous:
                previous = current
                self._events.publish(self._event_factory(current))


def thermal_snapshot() -> tuple[tuple[str, int], ...]:
    """Return only temperature-zone labels and millidegree readings."""
    from pathlib import Path
    readings: list[tuple[str, int]] = []
    for zone in Path("/sys/class/thermal").glob("thermal_zone*"):
        try:
            label = (zone / "type").read_text(encoding="utf-8").strip()
            value = int((zone / "temp").read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            continue
        readings.append((label, value))
    return tuple(sorted(readings))


def thermal_event(snapshot: tuple[tuple[str, int], ...]) -> PlatformEvent:
    return PlatformEvent(
        source="linux.sysfs.thermal", category=EventCategory.HARDWARE,
        type="hardware.thermal_state_changed",
        payload={"sensors_millidegrees_c": dict(snapshot)},
        metadata={"scope": "thermal_state", "origin": "bounded_sysfs_sampling", "interval_seconds": 5},
    )
