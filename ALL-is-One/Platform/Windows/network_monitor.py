"""Read-only Windows network-interface change monitor."""

from __future__ import annotations

import ctypes
import platform
from collections.abc import Callable
from threading import RLock

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class WindowsNetworkMonitor(PlatformMonitor):
    """Publish interface/path changes without inspecting network traffic."""

    _AF_UNSPEC = 0

    def __init__(self) -> None:
        self._events = EventBus()
        self._lock = RLock()
        self._notification_handle = ctypes.c_void_p()
        self._callback: object | None = None
        self._running = False

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Windows":
            raise RuntimeError("WindowsNetworkMonitor can run only on Windows.")
        with self._lock:
            if self._running:
                return
            callback_type = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)(
                None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_bool
            )
            self._callback = callback_type(self._handle_interface_change)
            result = ctypes.windll.iphlpapi.NotifyIpInterfaceChange(
                self._AF_UNSPEC, self._callback, None, False, ctypes.byref(self._notification_handle)
            )
            if result != 0:
                self._callback = None
                raise OSError(result, "Could not subscribe to Windows network-interface changes.")
            self._running = True

    def stop(self) -> None:
        with self._lock:
            if not self._running:
                return
            ctypes.windll.iphlpapi.CancelMibChangeNotify2(self._notification_handle)
            self._notification_handle = ctypes.c_void_p()
            self._callback = None
            self._running = False

    def _handle_interface_change(self, _context: object, _row: object, initial: bool) -> None:
        if initial:
            return
        self._events.publish(
            PlatformEvent(
                source="windows.NotifyIpInterfaceChange",
                category=EventCategory.NETWORK,
                type="network.path_changed",
                payload={"change": "interface_changed"},
                metadata={"scope": "network_interface", "origin": "NotifyIpInterfaceChange"},
            )
        )
