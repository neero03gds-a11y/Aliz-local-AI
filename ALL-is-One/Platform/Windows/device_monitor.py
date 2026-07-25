"""Read-only Windows device connection monitor."""

from __future__ import annotations

from collections.abc import Callable

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.Windows.message_monitor import WindowsMessageMonitor


class WindowsDeviceMonitor(WindowsMessageMonitor):
    """Normalize device arrival/removal broadcasts without opening a device."""

    _WM_DEVICECHANGE = 0x0219
    _DBT_DEVICEARRIVAL = 0x8000
    _DBT_DEVICEREMOVECOMPLETE = 0x8004

    def __init__(self) -> None:
        super().__init__("ALL-is Windows device monitor")
        self._events = EventBus()

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def _handle_message(self, message_id: int, wparam: int, _lparam: int) -> None:
        if message_id != self._WM_DEVICECHANGE:
            return
        kind = {self._DBT_DEVICEARRIVAL: "device_connected", self._DBT_DEVICEREMOVECOMPLETE: "device_disconnected"}.get(wparam)
        if kind is not None:
            self._publish_message({"kind": kind})

    def _publish_message(self, message: dict[str, object]) -> None:
        event_type = {"device_connected": "device.connected", "device_disconnected": "device.disconnected"}.get(message.get("kind"))
        if event_type is None:
            return
        self._events.publish(PlatformEvent(
            source="windows.WM_DEVICECHANGE", category=EventCategory.DEVICE,
            type=event_type, payload={},
            metadata={"scope": "device_connection", "origin": "WM_DEVICECHANGE"},
        ))
