"""Event-driven Linux monitor for user-visible X11 applications."""

from __future__ import annotations

import ctypes
import ctypes.util
import os
import platform
import select
import socket
from collections.abc import Callable
from threading import Event, RLock, Thread
from typing import Any

import psutil

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class LinuxProcessMonitor(PlatformMonitor):
    """Translate native EWMH client-list changes into application lifecycle.

    The monitor observes only the X11 root window's user-visible client list.
    It never scans command lines, process memory, document titles or the full
    process table. Wayland support requires a separately reviewed native
    protocol and is intentionally not emulated with polling.
    """

    _PROPERTY_CHANGE_MASK = 1 << 22
    _SUCCESS = 0
    _XA_WINDOW = 33
    _XA_CARDINAL = 6

    def __init__(self, *, display_name: str | None = None) -> None:
        self._display_name = display_name
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._thread: Thread | None = None
        self._stop_reader: socket.socket | None = None
        self._stop_writer: socket.socket | None = None
        self._startup_error: Exception | None = None
        self._running = False
        self._applications: dict[int, dict[str, Any]] = {}

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Linux":
            raise RuntimeError("LinuxProcessMonitor can run only on Linux.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._startup_error = None
            self._stop_reader, self._stop_writer = socket.socketpair()
            self._thread = Thread(
                target=self._run,
                name="ALL-is Linux X11 application monitor",
                daemon=True,
            )
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Linux application monitor did not become ready.")
        if self._startup_error is not None:
            thread = self._thread
            if thread is not None:
                thread.join(timeout=1)
            self._reset_stopped_state()
            raise RuntimeError("The Linux application monitor could not start.") from self._startup_error

    def stop(self) -> None:
        with self._lock:
            thread = self._thread
            writer = self._stop_writer
            if thread is None:
                return
        if writer is not None:
            try:
                writer.send(b"x")
            except OSError:
                pass
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Linux application monitor did not stop cleanly.")
        self._reset_stopped_state()

    def _reset_stopped_state(self) -> None:
        with self._lock:
            for endpoint in (self._stop_reader, self._stop_writer):
                if endpoint is not None:
                    endpoint.close()
            self._stop_reader = None
            self._stop_writer = None
            self._thread = None
            self._running = False
            self._applications.clear()

    def _run(self) -> None:
        display = None
        try:
            x11 = self._load_x11()
            display_value = self._display_name or os.environ.get("DISPLAY")
            if not display_value:
                raise RuntimeError("An X11 DISPLAY is required for application monitoring.")
            display = x11.XOpenDisplay(display_value.encode())
            if not display:
                raise RuntimeError("Could not open the configured X11 display.")
            root = x11.XDefaultRootWindow(display)
            client_list_atom = x11.XInternAtom(display, b"_NET_CLIENT_LIST", False)
            pid_atom = x11.XInternAtom(display, b"_NET_WM_PID", False)
            x11.XSelectInput(display, root, self._PROPERTY_CHANGE_MASK)
            self._applications = self._read_applications(
                x11, display, root, client_list_atom, pid_atom
            )
            connection = x11.XConnectionNumber(display)
            stop_reader = self._stop_reader
            if stop_reader is None:
                raise RuntimeError("The application monitor stop channel is unavailable.")
            with self._lock:
                self._running = True
            self._ready.set()
            event_buffer = (ctypes.c_long * 24)()
            while True:
                readable, _, _ = select.select([connection, stop_reader], [], [])
                if stop_reader in readable:
                    break
                if connection not in readable:
                    continue
                while x11.XPending(display):
                    x11.XNextEvent(display, ctypes.byref(event_buffer))
                current = self._read_applications(
                    x11, display, root, client_list_atom, pid_atom
                )
                self._reconcile_applications(current)
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if display:
                x11.XCloseDisplay(display)
            with self._lock:
                self._running = False
            self._ready.set()

    @staticmethod
    def _load_x11():
        library_name = ctypes.util.find_library("X11")
        if library_name is None:
            raise RuntimeError("libX11 is required for native application monitoring.")
        x11 = ctypes.CDLL(library_name)
        x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
        x11.XOpenDisplay.restype = ctypes.c_void_p
        x11.XDefaultRootWindow.argtypes = [ctypes.c_void_p]
        x11.XDefaultRootWindow.restype = ctypes.c_ulong
        x11.XInternAtom.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
        x11.XInternAtom.restype = ctypes.c_ulong
        x11.XSelectInput.argtypes = [ctypes.c_void_p, ctypes.c_ulong, ctypes.c_long]
        x11.XSelectInput.restype = ctypes.c_int
        x11.XConnectionNumber.argtypes = [ctypes.c_void_p]
        x11.XConnectionNumber.restype = ctypes.c_int
        x11.XPending.argtypes = [ctypes.c_void_p]
        x11.XPending.restype = ctypes.c_int
        x11.XNextEvent.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        x11.XNextEvent.restype = ctypes.c_int
        x11.XGetWindowProperty.argtypes = [
            ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_long,
            ctypes.c_long, ctypes.c_int, ctypes.c_ulong,
            ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_ulong), ctypes.POINTER(ctypes.c_ulong),
            ctypes.POINTER(ctypes.c_void_p),
        ]
        x11.XGetWindowProperty.restype = ctypes.c_int
        x11.XFree.argtypes = [ctypes.c_void_p]
        x11.XFree.restype = ctypes.c_int
        x11.XCloseDisplay.argtypes = [ctypes.c_void_p]
        x11.XCloseDisplay.restype = ctypes.c_int
        return x11

    @classmethod
    def _read_property(
        cls, x11, display, window: int, atom: int, expected_type: int
    ) -> tuple[int, ...]:
        actual_type = ctypes.c_ulong()
        actual_format = ctypes.c_int()
        item_count = ctypes.c_ulong()
        bytes_after = ctypes.c_ulong()
        value = ctypes.c_void_p()
        status = x11.XGetWindowProperty(
            display, window, atom, 0, 4096, False, expected_type,
            ctypes.byref(actual_type), ctypes.byref(actual_format),
            ctypes.byref(item_count), ctypes.byref(bytes_after), ctypes.byref(value),
        )
        if status != cls._SUCCESS or not value.value or actual_format.value != 32:
            if value.value:
                x11.XFree(value)
            return ()
        try:
            items = ctypes.cast(value, ctypes.POINTER(ctypes.c_ulong))
            return tuple(int(items[index]) for index in range(item_count.value))
        finally:
            x11.XFree(value)

    @classmethod
    def _read_applications(
        cls, x11, display, root: int, client_list_atom: int, pid_atom: int
    ) -> dict[int, dict[str, Any]]:
        applications: dict[int, dict[str, Any]] = {}
        windows = cls._read_property(
            x11, display, root, client_list_atom, cls._XA_WINDOW
        )
        for window in windows:
            pids = cls._read_property(x11, display, window, pid_atom, cls._XA_CARDINAL)
            if not pids or pids[0] <= 0:
                continue
            pid = pids[0]
            payload: dict[str, Any] = {"pid": pid}
            try:
                payload["name"] = psutil.Process(pid).name()
            except (psutil.Error, OSError):
                pass
            applications.setdefault(pid, payload)
        return applications

    def _reconcile_applications(self, current: dict[int, dict[str, Any]]) -> None:
        previous = self._applications
        for pid in sorted(current.keys() - previous.keys()):
            self._publish_application("application_launched", current[pid])
        for pid in sorted(previous.keys() - current.keys()):
            self._publish_application("application_terminated", previous[pid])
        self._applications = current

    def _publish_application(self, kind: str, application: dict[str, Any]) -> None:
        event_type = {
            "application_launched": "process.application_launched",
            "application_terminated": "process.application_terminated",
        }.get(kind)
        if event_type is None:
            return
        self._events.publish(
            PlatformEvent(
                source="linux.X11.EWMH",
                category=EventCategory.PROCESS,
                type=event_type,
                payload=application,
                metadata={"scope": "user_visible_applications", "origin": "X11_EWMH"},
            )
        )
