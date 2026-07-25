"""Read-only Windows session lock and unlock signal monitor."""

from __future__ import annotations

import ctypes
from collections.abc import Callable

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.Windows.message_monitor import WindowsMessageMonitor


class WindowsSessionMonitor(WindowsMessageMonitor):
    """Translate Windows session broadcasts without reading or controlling credentials."""

    _WM_WTSSESSION_CHANGE = 0x02B1
    _WTS_SESSION_LOCK = 0x0007
    _WTS_SESSION_UNLOCK = 0x0008
    _NOTIFY_FOR_THIS_SESSION = 0

    def __init__(self) -> None:
        super().__init__("ALL-is Windows Session Monitor")
        self._events = EventBus()

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def _on_window_created(self, window: int) -> None:
        wtsapi32 = ctypes.WinDLL("wtsapi32", use_last_error=True)
        wtsapi32.WTSRegisterSessionNotification.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
        wtsapi32.WTSRegisterSessionNotification.restype = ctypes.c_bool
        if not wtsapi32.WTSRegisterSessionNotification(ctypes.c_void_p(window), self._NOTIFY_FOR_THIS_SESSION):
            raise OSError(ctypes.get_last_error(), "Could not register Windows session notifications.")

    def _on_window_stopping(self, window: int) -> None:
        wtsapi32 = ctypes.WinDLL("wtsapi32", use_last_error=True)
        wtsapi32.WTSUnRegisterSessionNotification.argtypes = [ctypes.c_void_p]
        wtsapi32.WTSUnRegisterSessionNotification.restype = ctypes.c_bool
        wtsapi32.WTSUnRegisterSessionNotification(ctypes.c_void_p(window))

    def _handle_message(self, message_id: int, wparam: int, lparam: int) -> None:
        if message_id != self._WM_WTSSESSION_CHANGE:
            return
        event_type = {
            self._WTS_SESSION_LOCK: "session.locked",
            self._WTS_SESSION_UNLOCK: "session.unlocked",
        }.get(wparam)
        if event_type is None:
            return
        self._events.publish(PlatformEvent(
            source="windows.WTSSESSION_CHANGE", category=EventCategory.SESSION,
            type=event_type, metadata={"scope": "read_only", "monitor": "session"},
        ))
