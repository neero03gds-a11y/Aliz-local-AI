import platform

import pytest

if platform.system() != "Darwin":
    pytest.skip("MacOSMonitor requires macOS kqueue.", allow_module_level=True)

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.macOS.monitor import MacOSMonitor


def test_event_bus_delivers_normalized_events() -> None:
    received: list[PlatformEvent] = []
    bus = EventBus()
    unsubscribe = bus.subscribe(received.append)
    event = PlatformEvent(
        source="macOS.kqueue",
        category=EventCategory.FILE,
        type="filesystem.directory_changed",
    )

    bus.publish(event)
    unsubscribe()
    bus.publish(event)

    assert received == [event]


def test_monitor_is_inactive_until_started() -> None:
    monitor = MacOSMonitor()

    assert monitor.is_running() is False
