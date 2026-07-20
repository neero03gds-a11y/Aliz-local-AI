"""Read-only, structured discovery for the local macOS host.

Discovery describes the machine at a point in time.  It never changes system
state and does not execute shell commands.  Continuous change detection belongs
to :mod:`Platform.macOS.monitor`.
"""

from __future__ import annotations

import getpass
import importlib.metadata
import json
import os
import platform
import shutil
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import URLError
from urllib.request import urlopen

import psutil


class MacOSDiscovery:
    """Collect a JSON-serialisable, read-only description of a macOS host."""

    ADAPTER_VERSION = "0.2.0"
    OLLAMA_API_URL = "http://127.0.0.1:11434/api/tags"

    def run(self) -> dict[str, Any]:
        """Return one complete discovery snapshot.

        A missing permission, optional service or unsupported sensor is
        represented in its own field, not allowed to abort the snapshot.
        """
        return {
            "identity": self.identity_info(),
            "platform": self.platform_info(),
            "hardware": self.hardware_info(),
            "software": self.software_info(),
            "runtime": self.runtime_info(),
            "filesystem": self.filesystem_info(),
            "network": self.network_info(),
            "ai": self.ai_info(),
            "devices": self.devices_info(),
        }

    def identity_info(self) -> dict[str, Any]:
        return {
            "adapter": "macOS",
            "adapter_version": self.ADAPTER_VERSION,
            "discovery_version": "1.0",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    def platform_info(self) -> dict[str, Any]:
        boot_timestamp = self._safe_system_value(psutil.boot_time)
        boot_time = (
            datetime.fromtimestamp(boot_timestamp, tz=timezone.utc).isoformat()
            if boot_timestamp is not None
            else None
        )
        return {
            "system": platform.system(),
            "macos_version": platform.mac_ver()[0] or None,
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor() or None,
            "architecture": platform.architecture()[0],
            "hostname": socket.gethostname(),
            "boot_time": boot_time,
        }

    def hardware_info(self) -> dict[str, Any]:
        cpu_frequency = self._safe_system_value(psutil.cpu_freq)
        virtual_memory = self._safe_system_value(psutil.virtual_memory)
        swap_memory = self._safe_system_value(psutil.swap_memory)
        return {
            "cpu": {
                "physical_cores": psutil.cpu_count(logical=False),
                "logical_cores": psutil.cpu_count(logical=True),
                "frequency_mhz": self._frequency_info(cpu_frequency),
                "load_average": self._load_average(),
            },
            "memory": {
                "total_bytes": self._attribute_or_none(virtual_memory, "total"),
                "available_bytes": self._attribute_or_none(virtual_memory, "available"),
                "used_bytes": self._attribute_or_none(virtual_memory, "used"),
                "percent_used": self._attribute_or_none(virtual_memory, "percent"),
                "swap_total_bytes": self._attribute_or_none(swap_memory, "total"),
                "swap_used_bytes": self._attribute_or_none(swap_memory, "used"),
            },
        }

    def software_info(self) -> dict[str, Any]:
        return {
            "python": {
                "version": platform.python_version(),
                "implementation": platform.python_implementation(),
                "executable": sys.executable,
            },
            "package_count": self._package_count(),
            "applications": self._applications(),
        }

    def runtime_info(self) -> dict[str, Any]:
        home = Path.home()
        process_ids = self._safe_system_value(psutil.pids)
        return {
            "username": getpass.getuser(),
            "home": str(home),
            "cwd": str(Path.cwd()),
            "process_id": os.getpid(),
            "process_count": len(process_ids) if process_ids is not None else None,
            "environment_variable_names": sorted(os.environ),
        }

    def filesystem_info(self) -> dict[str, Any]:
        home = Path.home()
        return {
            "home": str(home),
            "home_exists": home.exists(),
            "home_writable": os.access(home, os.W_OK),
            "mounts": self._mounts(),
        }

    def network_info(self) -> dict[str, Any]:
        hostname = socket.gethostname()
        fqdn = socket.getfqdn(hostname)
        if fqdn.endswith(".ip6.arpa") or fqdn == hostname:
            fqdn = None

        return {
            "hostname": hostname,
            "fqdn": fqdn,
            "interfaces": self._network_interfaces(),
        }

    def ai_info(self) -> dict[str, Any]:
        ollama_models = self._ollama_models()
        ollama_home = Path.home() / ".ollama"
        return {
            "ollama": {
                "command_available": shutil.which("ollama") is not None,
                "data_directory": str(ollama_home),
                "data_directory_exists": ollama_home.is_dir(),
                "service_available": ollama_models is not None,
                "models": ollama_models or [],
            }
        }

    def devices_info(self) -> dict[str, Any]:
        battery = self._safe_system_value(getattr(psutil, "sensors_battery", lambda: None))
        temperatures = self._safe_system_value(
            getattr(psutil, "sensors_temperatures", lambda: {})
        ) or {}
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
    def _frequency_info(frequency: Any) -> dict[str, float | None]:
        if frequency is None:
            return {"current": None, "minimum": None, "maximum": None}
        return {"current": frequency.current, "minimum": frequency.min, "maximum": frequency.max}

    @staticmethod
    def _safe_system_value(function: Any) -> Any:
        """Return ``None`` when macOS restricts an optional system query."""
        try:
            return function()
        except (OSError, PermissionError):
            return None

    @staticmethod
    def _attribute_or_none(value: Any, attribute: str) -> Any:
        return getattr(value, attribute) if value is not None else None

    @staticmethod
    def _load_average() -> list[float] | None:
        try:
            return list(os.getloadavg())
        except OSError:
            return None

    @staticmethod
    def _package_count() -> int:
        return sum(1 for _ in importlib.metadata.distributions())

    @staticmethod
    def _applications() -> list[str]:
        applications: list[str] = []
        for directory in (Path("/Applications"), Path.home() / "Applications"):
            if directory.is_dir():
                applications.extend(sorted(item.name for item in directory.glob("*.app")))
        return applications

    @staticmethod
    def _mounts() -> list[dict[str, Any]]:
        usage_by_mount: dict[str, Any] = {}
        for partition in psutil.disk_partitions(all=False):
            try:
                usage_by_mount[partition.mountpoint] = psutil.disk_usage(partition.mountpoint)
            except (OSError, PermissionError):
                continue
        return [
            {
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "filesystem": partition.fstype,
                "options": partition.opts,
                "total_bytes": usage_by_mount[partition.mountpoint].total,
                "used_bytes": usage_by_mount[partition.mountpoint].used,
                "free_bytes": usage_by_mount[partition.mountpoint].free,
                "percent_used": usage_by_mount[partition.mountpoint].percent,
            }
            for partition in psutil.disk_partitions(all=False)
            if partition.mountpoint in usage_by_mount
        ]

    @staticmethod
    def _network_interfaces() -> dict[str, Any]:
        stats = psutil.net_if_stats()
        interfaces: dict[str, Any] = {}
        for name, addresses in psutil.net_if_addrs().items():
            interfaces[name] = {
                "is_up": stats.get(name).isup if name in stats else None,
                "speed_mbps": stats.get(name).speed if name in stats else None,
                "mtu": stats.get(name).mtu if name in stats else None,
                "addresses": [
                    {"family": str(address.family), "address": address.address,
                     "netmask": address.netmask, "broadcast": address.broadcast}
                    for address in addresses
                ],
            }
        return interfaces

    def _ollama_models(self) -> list[dict[str, Any]] | None:
        try:
            with urlopen(self.OLLAMA_API_URL, timeout=0.5) as response:
                payload = json.load(response)
        except (OSError, TimeoutError, URLError, json.JSONDecodeError):
            return None
        return [
            {"name": model.get("name"), "size_bytes": model.get("size"),
             "modified_at": model.get("modified_at")}
            for model in payload.get("models", [])
        ]
