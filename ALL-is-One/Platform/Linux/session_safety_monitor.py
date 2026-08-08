"""Read-only systemd-logind session safety monitor."""

from __future__ import annotations

import ctypes
import ctypes.util
import os
import platform
import select
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timezone
from threading import Event, RLock, Thread

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.Linux.local_principal import LinuxLocalPrincipalProvider
from Platform.monitor import PlatformMonitor


@dataclass(frozen=True, slots=True)
class LinuxSessionState:
    exists: bool
    active: bool
    locked: bool | None
    remote: bool
    seat_id: str | None


class LinuxSessionSafetyMonitor(PlatformMonitor):
    """Translate logind changes for exactly one process-bound session."""

    def __init__(self, session_id: str | None = None) -> None:
        self._session_id = session_id
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._thread: Thread | None = None
        self._stop_reader: int | None = None
        self._stop_writer: int | None = None
        self._running = False
        self._startup_error: Exception | None = None

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def discover(self) -> dict[str, object]:
        """Return one current, content-free session evidence snapshot."""
        if platform.system() != "Linux":
            return self._unknown_evidence("unsupported_platform")
        session_id = self._session_id or LinuxLocalPrincipalProvider._session_id()
        if not session_id:
            return self._unknown_evidence("logind_session_unavailable")
        library = self._library()
        self._configure(library)
        bus = ctypes.c_void_p()
        if library.sd_bus_open_system(ctypes.byref(bus)) < 0:
            return self._unknown_evidence("system_bus_unavailable")
        try:
            self._session_id = session_id
            path = self._session_path(library, session_id)
            state = self._read_state(library, bus, path)
            display = LinuxLocalPrincipalProvider._display_protocol(session_id)
            return self._normalize_evidence(state, display)
        finally:
            library.sd_bus_flush_close_unref(bus)

    @staticmethod
    def _unknown_evidence(reason: str) -> dict[str, object]:
        return {
            "session": "unknown", "lock": "unknown", "display_protocol": "unknown",
            "remote": None, "seat_id": None, "availability": False, "reason": reason,
            "evidence_freshness": "current_read", "evidence_source": "linux.systemd.logind",
            "observed_at": datetime.now(timezone.utc).isoformat(),
        }

    @staticmethod
    def _normalize_evidence(state: LinuxSessionState, display: str) -> dict[str, object]:
        return {
            "session": "active" if state.active else "inactive" if state.exists else "unknown",
            "lock": "locked" if state.locked is True else "unlocked" if state.locked is False else "unknown",
            "display_protocol": display if display in {"x11", "wayland"} else "unknown",
            "remote": state.remote, "seat_id": state.seat_id, "availability": state.exists,
            "reason": "logind_session_observed" if state.exists else "session_unavailable",
            "evidence_freshness": "current_read", "evidence_source": "linux.systemd.logind",
            "observed_at": datetime.now(timezone.utc).isoformat(),
        }

    def start(self) -> None:
        if platform.system() != "Linux":
            raise RuntimeError("LinuxSessionSafetyMonitor can run only on Linux.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._startup_error = None
            self._stop_reader, self._stop_writer = os.pipe2(os.O_NONBLOCK | os.O_CLOEXEC)
            self._thread = Thread(target=self._run, name="ALL-is Linux logind session monitor", daemon=True)
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Linux session monitor did not become ready.")
        if self._startup_error is not None:
            error = self._startup_error
            self.stop()
            raise RuntimeError("The Linux session monitor could not start.") from error

    def stop(self) -> None:
        with self._lock:
            thread, writer = self._thread, self._stop_writer
            if thread is None:
                return
        if writer is not None:
            try:
                os.write(writer, b"x")
            except OSError:
                pass
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Linux session monitor did not stop cleanly.")
        with self._lock:
            for descriptor in (self._stop_reader, self._stop_writer):
                if descriptor is not None:
                    os.close(descriptor)
            self._stop_reader = self._stop_writer = None
            self._thread = None
            self._running = False

    def _run(self) -> None:
        monitor = ctypes.c_void_p()
        bus = ctypes.c_void_p()
        try:
            library = self._library()
            session_id = self._session_id or LinuxLocalPrincipalProvider._session_id()
            if not session_id:
                raise RuntimeError("The current process is not attached to a logind session.")
            self._session_id = session_id
            self._configure(library)
            if library.sd_login_monitor_new(b"session", ctypes.byref(monitor)) < 0:
                raise RuntimeError("Cannot create the logind session monitor.")
            if library.sd_bus_open_system(ctypes.byref(bus)) < 0:
                raise RuntimeError("Cannot open the system bus for LockedHint.")
            path = self._session_path(library, session_id)
            previous = self._read_state(library, bus, path)
            descriptor = library.sd_login_monitor_get_fd(monitor)
            if descriptor < 0:
                raise RuntimeError("The logind session monitor has no event descriptor.")
            stop_reader = self._stop_reader
            if stop_reader is None:
                raise RuntimeError("The session monitor stop channel is unavailable.")
            with self._lock:
                self._running = True
            self._ready.set()
            while True:
                readable, _, _ = select.select([descriptor, stop_reader], [], [])
                if stop_reader in readable:
                    break
                if descriptor in readable:
                    library.sd_login_monitor_flush(monitor)
                    current = self._read_state(library, bus, path)
                    self._reconcile(previous, current)
                    previous = current
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if monitor:
                self._library().sd_login_monitor_unref(monitor)
            if bus:
                self._library().sd_bus_flush_close_unref(bus)
            with self._lock:
                self._running = False
            self._ready.set()

    @staticmethod
    def _library() -> ctypes.CDLL:
        name = ctypes.util.find_library("systemd")
        if not name:
            raise RuntimeError("libsystemd is unavailable.")
        return ctypes.CDLL(name)

    @staticmethod
    def _configure(library: ctypes.CDLL) -> None:
        library.sd_login_monitor_new.argtypes = [ctypes.c_char_p, ctypes.POINTER(ctypes.c_void_p)]
        library.sd_login_monitor_new.restype = ctypes.c_int
        library.sd_login_monitor_get_fd.argtypes = [ctypes.c_void_p]
        library.sd_login_monitor_get_fd.restype = ctypes.c_int
        library.sd_login_monitor_flush.argtypes = [ctypes.c_void_p]
        library.sd_login_monitor_flush.restype = ctypes.c_int
        library.sd_bus_open_system.argtypes = [ctypes.POINTER(ctypes.c_void_p)]
        library.sd_bus_open_system.restype = ctypes.c_int

    @staticmethod
    def _session_path(library: ctypes.CDLL, session_id: str) -> str:
        value = ctypes.c_char_p()
        library.sd_bus_path_encode.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.POINTER(ctypes.c_char_p)]
        library.sd_bus_path_encode.restype = ctypes.c_int
        if library.sd_bus_path_encode(b"/org/freedesktop/login1/session", session_id.encode(), ctypes.byref(value)) < 0:
            raise RuntimeError("The logind session object path is unavailable.")
        return LinuxLocalPrincipalProvider._take_string(value)

    def _read_state(self, library: ctypes.CDLL, bus: ctypes.c_void_p, path: str) -> LinuxSessionState:
        session_id = self._session_id
        if not session_id:
            return LinuxSessionState(False, False, None, False, None)
        try:
            active = LinuxLocalPrincipalProvider._session_boolean(session_id, "sd_session_is_active")
            remote = LinuxLocalPrincipalProvider._session_boolean(session_id, "sd_session_is_remote")
            seat = LinuxLocalPrincipalProvider._session_string(session_id, "sd_session_get_seat")
        except RuntimeError:
            return LinuxSessionState(False, False, None, False, None)
        locked = ctypes.c_int()
        library.sd_bus_get_property_trivial.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_char, ctypes.c_void_p]
        library.sd_bus_get_property_trivial.restype = ctypes.c_int
        result = library.sd_bus_get_property_trivial(
            bus, b"org.freedesktop.login1", path.encode(), b"org.freedesktop.login1.Session",
            b"LockedHint", None, b"b", ctypes.byref(locked),
        )
        lock_state = bool(locked.value) if result >= 0 else None
        return LinuxSessionState(True, active, lock_state, remote, seat)

    def _reconcile(self, previous: LinuxSessionState, current: LinuxSessionState) -> None:
        changes: list[str] = []
        if previous.exists != current.exists:
            changes.append("security.session_started" if current.exists else "security.session_ended")
            if not current.exists:
                self._publish_changes(changes, current)
                return
        if previous.active != current.active:
            changes.append("security.session_activated" if current.active else "security.session_deactivated")
        if previous.locked is not None and current.locked is not None and previous.locked != current.locked:
            changes.append("security.session_locked" if current.locked else "security.session_unlocked")
        if previous.seat_id != current.seat_id and previous.exists and current.exists:
            changes.append("security.session_seat_changed")
        self._publish_changes(changes, current)

    def _publish_changes(self, changes: list[str], current: LinuxSessionState) -> None:
        for event_type in changes:
            self._events.publish(PlatformEvent(
                source="linux.systemd.logind", category=EventCategory.SESSION, type=event_type,
                payload={"session_id": self._session_id, "remote": current.remote, "seat_id": current.seat_id},
                metadata={"scope": "session_safety", "origin": "sd_login_monitor", "read_only": True},
            ))
