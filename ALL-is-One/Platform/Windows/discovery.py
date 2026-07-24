"""Read-only Windows host discovery for the platform adapter."""

from __future__ import annotations

import getpass
import os
import platform
import socket
import sys
from datetime import datetime, timezone
from typing import Any

import psutil


class WindowsDiscovery:
    """Collect a small, JSON-serialisable snapshot without changing the host."""

    ADAPTER_VERSION = "0.1.0"

    def run(self) -> dict[str, Any]:
        boot_timestamp = self._safe(psutil.boot_time)
        memory = self._safe(psutil.virtual_memory)
        return {
            "identity": {
                "adapter": "Windows",
                "adapter_version": self.ADAPTER_VERSION,
                "discovery_version": "1.0",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            },
            "platform": {
                "system": platform.system(),
                "release": platform.release(),
                "version": platform.version(),
                "machine": platform.machine(),
                "processor": platform.processor() or None,
                "architecture": platform.architecture()[0],
                "hostname": socket.gethostname(),
                "boot_time": self._timestamp(boot_timestamp),
            },
            "hardware": {
                "cpu": {
                    "physical_cores": self._safe(lambda: psutil.cpu_count(logical=False)),
                    "logical_cores": self._safe(lambda: psutil.cpu_count(logical=True)),
                },
                "memory": {
                    "total_bytes": getattr(memory, "total", None),
                    "available_bytes": getattr(memory, "available", None),
                    "used_bytes": getattr(memory, "used", None),
                    "percent_used": getattr(memory, "percent", None),
                },
            },
            "runtime": {
                "username": getpass.getuser(),
                "cwd": os.getcwd(),
                "process_id": os.getpid(),
                "python": {"version": platform.python_version(), "executable": sys.executable},
            },
            "network": {"hostname": socket.gethostname(), "interfaces": self._interfaces()},
        }

    @staticmethod
    def _safe(function: Any) -> Any:
        try:
            return function()
        except (OSError, PermissionError):
            return None

    @staticmethod
    def _timestamp(value: float | None) -> str | None:
        return None if value is None else datetime.fromtimestamp(value, tz=timezone.utc).isoformat()

    @classmethod
    def _interfaces(cls) -> dict[str, Any]:
        stats = cls._safe(psutil.net_if_stats) or {}
        addresses = cls._safe(psutil.net_if_addrs) or {}
        return {
            name: {
                "is_up": stats.get(name).isup if name in stats else None,
                "speed_mbps": stats.get(name).speed if name in stats else None,
                "addresses": [
                    {"family": str(item.family), "address": item.address,
                     "netmask": item.netmask, "broadcast": item.broadcast}
                    for item in entries
                ],
            }
            for name, entries in addresses.items()
        }
