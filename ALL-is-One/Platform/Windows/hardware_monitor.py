"""Read-only Windows power and sleep/wake monitor."""

from __future__ import annotations

from collections.abc import Callable

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.Windows.message_monitor import WindowsMessageMonitor


class WindowsHardwareMonitor(WindowsMessageMonitor):
    """Normalize Windows power broadcasts without changing power settings."""

    _WM_POWERBROADCAST = 0x0218
    _PBT_APMSUSPEND = 0x0004
    _PBT_APMRESUMEAUTOMATIC = 0x0012
    _PBT_APMPOWERSTATUSCHANGE = 0x000A

    def __init__(self) -> None:
        super().__init__("ALL-is Windows hardware monitor")
        self._events = EventBus()

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def _handle_message(self, message_id: int, wparam: int, _lparam: int) -> None:
        if message_id != self._WM_POWERBROADCAST:
            return
        kind = {
            self._PBT_APMSUSPEND: "system_will_sleep",
            self._PBT_APMRESUMEAUTOMATIC: "system_did_wake",
            self._PBT_APMPOWERSTATUSCHANGE: "power_state_changed",
        }.get(wparam)
        if kind is not None:
            self._publish_message({"kind": kind})

    def _publish_message(self, message: dict[str, object]) -> None:
        event_type = {
            "power_state_changed": "hardware.power_state_changed",
            "system_will_sleep": "hardware.system_will_sleep",
            "system_did_wake": "hardware.system_did_wake",
        }.get(message.get("kind"))
        if event_type is None:
            return
        self._events.publish(PlatformEvent(
            source="windows.WM_POWERBROADCAST", category=EventCategory.HARDWARE,
            type=event_type, payload={},
            metadata={"scope": "read_only", "monitor": "hardware", "origin": "WM_POWERBROADCAST"},
        ))
