"""Prompt-free Linux desktop-notification readiness."""

from __future__ import annotations

import ctypes.util
import platform
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path

from Platform.notification import NotificationCapabilitySnapshot
from Platform.Linux.local_principal import LinuxLocalPrincipalProvider


class LinuxNotificationDiscovery:
    SOURCE = "linux.libnotify+desktop_dbus"

    def __init__(self, *, protocol_reader: Callable[[], str] | None = None) -> None:
        self._protocol_reader = protocol_reader or self._session_protocol

    def discover(self) -> NotificationCapabilitySnapshot:
        protocol = self._protocol_reader() if platform.system() == "Linux" else "unknown"
        framework = ctypes.util.find_library("notify") is not None
        desktop_bus = Path(f"/run/user/{__import__('os').getuid()}/bus").is_socket()
        ready = framework and desktop_bus and protocol in {"x11", "wayland"}
        return NotificationCapabilitySnapshot(
            "linux", datetime.now(timezone.utc), framework, desktop_bus,
            "authorized" if ready else "unknown", False, self.SOURCE,
        )

    @staticmethod
    def _session_protocol() -> str:
        return LinuxLocalPrincipalProvider._display_protocol(LinuxLocalPrincipalProvider._session_id())
