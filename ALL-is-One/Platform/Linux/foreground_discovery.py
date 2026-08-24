"""Payload-free X11 foreground application and window evidence."""

from __future__ import annotations

import ctypes
import os
import platform
from collections.abc import Callable
from datetime import datetime, timezone

import psutil

from Platform.foreground import ForegroundApplicationSnapshot, ForegroundWindowFact
from Platform.Linux.local_principal import LinuxLocalPrincipalProvider
from Platform.Linux.process_monitor import LinuxProcessMonitor


class LinuxForegroundDiscovery:
    """Read one EWMH active-window snapshot; never inspect pixels or content."""

    SOURCE = "linux.X11.EWMH._NET_ACTIVE_WINDOW"

    def __init__(
        self,
        *,
        display_name: str | None = None,
        protocol_reader: Callable[[], str] | None = None,
        native_reader: Callable[[], ForegroundApplicationSnapshot] | None = None,
    ) -> None:
        self._display_name = display_name
        self._protocol_reader = protocol_reader or self._session_protocol
        self._native_reader = native_reader or self._read_x11

    def capability(self) -> dict[str, object]:
        protocol = self._protocol_reader()
        normalized = protocol if protocol in {"x11", "wayland"} else "unknown"
        available = platform.system() == "Linux" and normalized == "x11"
        reason = "x11_ewmh_available" if available else (
            "wayland_window_orientation_unsupported" if normalized == "wayland" else "display_protocol_unknown"
        )
        return {
            "available": available,
            "display_protocol": normalized,
            "reason": reason,
            "source": self.SOURCE,
            "reads_window_content": False,
        }

    def read(self) -> ForegroundApplicationSnapshot:
        capability = self.capability()
        if not capability["available"]:
            raise RuntimeError(str(capability["reason"]))
        return self._native_reader()

    @staticmethod
    def _session_protocol() -> str:
        return LinuxLocalPrincipalProvider._display_protocol(
            LinuxLocalPrincipalProvider._session_id()
        )

    def _read_x11(self) -> ForegroundApplicationSnapshot:
        x11 = LinuxProcessMonitor._load_x11()
        self._configure_geometry(x11)
        display_name = self._display_name or os.environ.get("DISPLAY")
        if not display_name:
            raise RuntimeError("x11_display_unavailable")
        display = x11.XOpenDisplay(display_name.encode())
        if not display:
            raise RuntimeError("x11_display_unavailable")
        try:
            root = x11.XDefaultRootWindow(display)
            active_atom = x11.XInternAtom(display, b"_NET_ACTIVE_WINDOW", False)
            pid_atom = x11.XInternAtom(display, b"_NET_WM_PID", False)
            active = LinuxProcessMonitor._read_property(x11, display, root, active_atom, LinuxProcessMonitor._XA_WINDOW)
            if not active or active[0] <= 0:
                raise RuntimeError("foreground_window_unavailable")
            window_id = active[0]
            pids = LinuxProcessMonitor._read_property(x11, display, window_id, pid_atom, LinuxProcessMonitor._XA_CARDINAL)
            if not pids or pids[0] <= 0:
                raise RuntimeError("foreground_pid_unavailable")
            pid = pids[0]
            try:
                name = psutil.Process(pid).name()
            except (psutil.Error, OSError) as error:
                raise RuntimeError("foreground_application_unavailable") from error
            geometry = self._geometry(x11, display, root, window_id, pid)
            return ForegroundApplicationSnapshot(
                "linux", datetime.now(timezone.utc), pid, name, None, "regular",
                geometry, self.SOURCE, False,
            )
        finally:
            x11.XCloseDisplay(display)

    @staticmethod
    def _configure_geometry(x11: ctypes.CDLL) -> None:
        x11.XGetGeometry.argtypes = [
            ctypes.c_void_p, ctypes.c_ulong, ctypes.POINTER(ctypes.c_ulong),
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_uint), ctypes.POINTER(ctypes.c_uint),
            ctypes.POINTER(ctypes.c_uint), ctypes.POINTER(ctypes.c_uint),
        ]
        x11.XGetGeometry.restype = ctypes.c_int
        x11.XTranslateCoordinates.argtypes = [
            ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_int, ctypes.c_int,
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_ulong),
        ]
        x11.XTranslateCoordinates.restype = ctypes.c_int

    @staticmethod
    def _geometry(x11: ctypes.CDLL, display: int, root: int, window: int, pid: int) -> ForegroundWindowFact:
        returned_root = ctypes.c_ulong(); x = ctypes.c_int(); y = ctypes.c_int()
        width = ctypes.c_uint(); height = ctypes.c_uint(); border = ctypes.c_uint(); depth = ctypes.c_uint()
        if not x11.XGetGeometry(display, window, ctypes.byref(returned_root), ctypes.byref(x), ctypes.byref(y), ctypes.byref(width), ctypes.byref(height), ctypes.byref(border), ctypes.byref(depth)):
            raise RuntimeError("foreground_geometry_unavailable")
        root_x = ctypes.c_int(); root_y = ctypes.c_int(); child = ctypes.c_ulong()
        if not x11.XTranslateCoordinates(display, window, root, 0, 0, ctypes.byref(root_x), ctypes.byref(root_y), ctypes.byref(child)):
            raise RuntimeError("foreground_geometry_unavailable")
        return ForegroundWindowFact(window, pid, root_x.value, root_y.value, width.value, height.value, True)
