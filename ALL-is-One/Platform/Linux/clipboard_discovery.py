"""Content-free X11 clipboard readiness and metadata discovery."""

from __future__ import annotations

import os
import ctypes
import platform
import shutil
from collections.abc import Callable
from datetime import datetime, timezone

from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.Linux.local_principal import LinuxLocalPrincipalProvider
from Platform.Linux.process_monitor import LinuxProcessMonitor


class LinuxClipboardDiscovery:
    SOURCE = "linux.X11.XGetSelectionOwner"

    def __init__(self, *, display_name: str | None = None, xclip_path: str | None = None, protocol_reader: Callable[[], str] | None = None) -> None:
        self._display_name = display_name
        self._xclip_path = xclip_path if xclip_path is not None else self._trusted_xclip_path()
        self._protocol_reader = protocol_reader or self._session_protocol

    def capability(self) -> dict[str, object]:
        protocol = self._protocol_reader() if platform.system() == "Linux" else "unknown"
        available = protocol == "x11" and self._xclip_path is not None
        return {
            "available": available, "display_protocol": protocol,
            "write_tool": self._xclip_path, "reason": "xclip_available" if available else "x11_xclip_required",
            "reads_content": False, "history_enabled": False,
        }

    @staticmethod
    def _session_protocol() -> str:
        return LinuxLocalPrincipalProvider._display_protocol(LinuxLocalPrincipalProvider._session_id())

    def discover(self) -> ClipboardMetadataSnapshot:
        if not self.capability()["available"]:
            raise RuntimeError("x11_xclip_required")
        x11 = LinuxProcessMonitor._load_x11()
        x11.XGetSelectionOwner.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
        x11.XGetSelectionOwner.restype = ctypes.c_ulong
        display_name = self._display_name or os.environ.get("DISPLAY")
        if not display_name:
            raise RuntimeError("x11_display_unavailable")
        display = x11.XOpenDisplay(display_name.encode())
        if not display:
            raise RuntimeError("x11_display_unavailable")
        try:
            clipboard = x11.XInternAtom(display, b"CLIPBOARD", False)
            owner = int(x11.XGetSelectionOwner(display, clipboard) or 0)
            return ClipboardMetadataSnapshot(
                "linux", datetime.now(timezone.utc), owner, ("other",) if owner else (),
                owner > 0, self.SOURCE, False,
            )
        finally:
            x11.XCloseDisplay(display)

    @staticmethod
    def _trusted_xclip_path() -> str | None:
        candidate = shutil.which("xclip")
        fixed = "/usr/bin/xclip"
        if candidate and os.path.realpath(candidate) == fixed and os.path.isfile(fixed) and os.access(fixed, os.X_OK):
            return fixed
        return None
