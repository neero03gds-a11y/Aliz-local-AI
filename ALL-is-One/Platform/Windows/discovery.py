"""Read-only Windows host discovery for the platform adapter."""

from __future__ import annotations

import getpass
import importlib.metadata
import os
import platform
import socket
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import psutil


class WindowsDiscovery:
    """Collect a small, JSON-serialisable snapshot without changing the host."""

    ADAPTER_VERSION = "0.1.0"
    _KNOWN_TOOLS = {
        "git": ("git", "version_control"),
        "vscode": ("code", "editor"),
        "ripgrep": ("rg", "search"),
        "docker": ("docker", "container_runtime"),
        "python": ("python", "python_runtime"),
        "powershell": ("powershell", "shell"),
        "ollama": ("ollama", "local_ai_runtime"),
    }

    def run(self) -> dict[str, Any]:
        boot_timestamp = self._safe(psutil.boot_time)
        memory = self._safe(psutil.virtual_memory)
        swap = self._safe(psutil.swap_memory)
        frequency = self._safe(psutil.cpu_freq)
        home = Path.home()
        process_ids = self._safe(psutil.pids)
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
                    "frequency_mhz": self._frequency_info(frequency),
                },
                "memory": {
                    "total_bytes": getattr(memory, "total", None),
                    "available_bytes": getattr(memory, "available", None),
                    "used_bytes": getattr(memory, "used", None),
                    "percent_used": getattr(memory, "percent", None),
                    "swap_total_bytes": getattr(swap, "total", None),
                    "swap_used_bytes": getattr(swap, "used", None),
                },
            },
            "software": self._software_info(),
            "runtime": {
                "username": getpass.getuser(),
                "home": str(home),
                "cwd": os.getcwd(),
                "process_id": os.getpid(),
                "process_count": len(process_ids) if process_ids is not None else None,
                "environment_variable_names": sorted(os.environ),
                "python": {"version": platform.python_version(), "executable": sys.executable},
            },
            "filesystem": self._filesystem_info(home),
            "network": self._network_info(),
            "ai": self._ai_info(home),
            "devices": self._devices_info(),
        }

    def _software_info(self) -> dict[str, Any]:
        return {
            "python": {
                "version": platform.python_version(),
                "implementation": platform.python_implementation(),
                "executable": sys.executable,
            },
            "package_count": sum(1 for _ in importlib.metadata.distributions()),
            "tool_catalog": self._tool_catalog(),
        }

    @staticmethod
    def _filesystem_info(home: Path) -> dict[str, Any]:
        return {
            "home": str(home),
            "home_exists": home.exists(),
            "home_writable": os.access(home, os.W_OK),
            "mounts": WindowsDiscovery._mounts(),
        }

    @staticmethod
    def _network_info() -> dict[str, Any]:
        hostname = socket.gethostname()
        fqdn = socket.getfqdn(hostname)
        return {
            "hostname": hostname,
            "fqdn": None if fqdn == hostname or fqdn.endswith(".ip6.arpa") else fqdn,
            "interfaces": WindowsDiscovery._interfaces(),
        }

    @staticmethod
    def _ai_info(home: Path) -> dict[str, Any]:
        ollama_home = home / ".ollama"
        return {
            "ollama": {
                "command_available": shutil.which("ollama") is not None,
                "data_directory": str(ollama_home),
                "data_directory_exists": ollama_home.is_dir(),
                "service_available": None,
                "models": [],
            }
        }

    @classmethod
    def _devices_info(cls) -> dict[str, Any]:
        battery = cls._safe(getattr(psutil, "sensors_battery", lambda: None))
        temperatures = cls._safe(getattr(psutil, "sensors_temperatures", lambda: {})) or {}
        return {
            "battery": None if battery is None else {
                "percent": battery.percent,
                "plugged_in": battery.power_plugged,
                "seconds_remaining": battery.secsleft,
            },
            "temperatures": {
                name: [
                    {"label": item.label or None, "current_celsius": item.current,
                     "high_celsius": item.high or None, "critical_celsius": item.critical or None}
                    for item in entries
                ]
                for name, entries in temperatures.items()
            },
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

    @staticmethod
    def _frequency_info(value: Any) -> dict[str, float | None]:
        if value is None:
            return {"current": None, "minimum": None, "maximum": None}
        return {"current": value.current, "minimum": value.min, "maximum": value.max}

    @classmethod
    def _tool_catalog(cls) -> dict[str, dict[str, str | bool]]:
        return {
            identifier: {
                "command": command,
                "role": role,
                "available": shutil.which(command) is not None,
            }
            for identifier, (command, role) in cls._KNOWN_TOOLS.items()
        }

    @classmethod
    def _mounts(cls) -> list[dict[str, Any]]:
        mounts: list[dict[str, Any]] = []
        for partition in cls._safe(lambda: psutil.disk_partitions(all=False)) or ():
            usage = cls._safe(lambda mount=partition.mountpoint: psutil.disk_usage(mount))
            if usage is None:
                continue
            mounts.append({
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "filesystem": partition.fstype,
                "options": partition.opts,
                "total_bytes": usage.total,
                "used_bytes": usage.used,
                "free_bytes": usage.free,
                "percent_used": usage.percent,
            })
        return mounts

    @classmethod
    def _interfaces(cls) -> dict[str, Any]:
        stats = cls._safe(psutil.net_if_stats) or {}
        addresses = cls._safe(psutil.net_if_addrs) or {}
        return {
            name: {
                "is_up": stats.get(name).isup if name in stats else None,
                "speed_mbps": stats.get(name).speed if name in stats else None,
                "mtu": stats.get(name).mtu if name in stats else None,
                "addresses": [
                    {"family": str(item.family), "address": item.address,
                     "netmask": item.netmask, "broadcast": item.broadcast}
                    for item in entries
                ],
            }
            for name, entries in addresses.items()
        }
