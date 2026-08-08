"""Native systemd-logind sleep/wake signal monitor."""

from __future__ import annotations

import ctypes
import ctypes.util
import platform
from collections.abc import Callable
from threading import Event, RLock, Thread

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class LinuxSleepMonitor(PlatformMonitor):
    """Observe logind PrepareForSleep over sd-bus without controlling power."""

    _CALLBACK = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)

    def __init__(self) -> None:
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._stop = Event()
        self._thread: Thread | None = None
        self._running = False
        self._startup_error: Exception | None = None
        self._callback_ref = self._CALLBACK(self._handle_signal)

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Linux":
            raise RuntimeError("LinuxSleepMonitor can run only on Linux.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._stop.clear()
            self._startup_error = None
            self._thread = Thread(target=self._run, name="ALL-is Linux logind sleep monitor", daemon=True)
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Linux sleep monitor did not become ready.")
        if self._startup_error is not None:
            error = self._startup_error
            self.stop()
            raise RuntimeError("The Linux sleep monitor could not start.") from error

    def stop(self) -> None:
        with self._lock:
            thread = self._thread
            if thread is None:
                return
            self._stop.set()
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Linux sleep monitor did not stop cleanly.")
        with self._lock:
            self._thread = None
            self._running = False

    def _run(self) -> None:
        bus = ctypes.c_void_p()
        library: ctypes.CDLL | None = None
        try:
            name = ctypes.util.find_library("systemd")
            if not name:
                raise RuntimeError("libsystemd is unavailable.")
            library = ctypes.CDLL(name)
            library.sd_bus_open_system.argtypes = [ctypes.POINTER(ctypes.c_void_p)]
            library.sd_bus_open_system.restype = ctypes.c_int
            library.sd_bus_match_signal.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p), ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, self._CALLBACK, ctypes.c_void_p]
            library.sd_bus_match_signal.restype = ctypes.c_int
            library.sd_bus_process.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p)]
            library.sd_bus_process.restype = ctypes.c_int
            library.sd_bus_wait.argtypes = [ctypes.c_void_p, ctypes.c_uint64]
            library.sd_bus_wait.restype = ctypes.c_int
            if library.sd_bus_open_system(ctypes.byref(bus)) < 0:
                raise RuntimeError("Cannot open the system bus.")
            slot = ctypes.c_void_p()
            result = library.sd_bus_match_signal(
                bus, ctypes.byref(slot), b"org.freedesktop.login1", b"/org/freedesktop/login1",
                b"org.freedesktop.login1.Manager", b"PrepareForSleep", self._callback_ref, None,
            )
            if result < 0:
                raise RuntimeError("Cannot subscribe to logind PrepareForSleep.")
            with self._lock:
                self._running = True
            self._ready.set()
            while not self._stop.is_set():
                while library.sd_bus_process(bus, None) > 0:
                    pass
                library.sd_bus_wait(bus, 500_000)
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if library is not None and bus:
                library.sd_bus_flush_close_unref(bus)
            with self._lock:
                self._running = False
            self._ready.set()

    def _handle_signal(self, message: int, _userdata: int, _error: int) -> int:
        try:
            library = ctypes.CDLL(ctypes.util.find_library("systemd") or "libsystemd.so.0")
            library.sd_bus_message_read_basic.argtypes = [ctypes.c_void_p, ctypes.c_char, ctypes.c_void_p]
            library.sd_bus_message_read_basic.restype = ctypes.c_int
            preparing = ctypes.c_int()
            if library.sd_bus_message_read_basic(message, b"b", ctypes.byref(preparing)) < 0:
                return 0
            self._events.publish(PlatformEvent(
                source="linux.systemd.logind", category=EventCategory.HARDWARE,
                type="hardware.system_will_sleep" if preparing.value else "hardware.system_did_wake",
                payload={}, metadata={"scope": "system_sleep", "origin": "logind_dbus"},
            ))
        except Exception:
            return 0
        return 0
