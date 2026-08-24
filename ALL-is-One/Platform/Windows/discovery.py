"""Read-only Windows host discovery for the platform adapter."""

from __future__ import annotations

import getpass
import importlib.metadata
import json
import os
import platform
import socket
import shutil
import sys
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import URLError
from urllib.request import urlopen

import psutil
from Platform.Windows.voice_discovery import WindowsVoiceDiscovery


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
    OLLAMA_API_URL = "http://127.0.0.1:11434/api/tags"

    def __init__(self, voice_discovery: WindowsVoiceDiscovery | None = None) -> None:
        self._voice_discovery = voice_discovery or WindowsVoiceDiscovery()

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
            "voice": self._voice_discovery.describe(),
        }

    def _software_info(self) -> dict[str, Any]:
        application_catalog = self._application_catalog()
        return {
            "python": {
                "version": platform.python_version(),
                "implementation": platform.python_implementation(),
                "executable": sys.executable,
            },
            "package_count": sum(1 for _ in importlib.metadata.distributions()),
            "tool_catalog": self._tool_catalog(),
            "application_catalog": application_catalog,
            "applications": [application["name"] for application in application_catalog],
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

    @classmethod
    def _ai_info(cls, home: Path) -> dict[str, Any]:
        ollama_home = home / ".ollama"
        ollama_models = cls._ollama_models()
        return {
            "ollama": {
                "command_available": shutil.which("ollama") is not None,
                "data_directory": str(ollama_home),
                "data_directory_exists": ollama_home.is_dir(),
                "service_available": ollama_models is not None,
                "models": ollama_models or [],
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

    @classmethod
    def _application_catalog(cls, records: list[dict[str, Any]] | None = None) -> list[dict[str, str | None]]:
        """Normalize uninstall records without launching or modifying applications."""
        catalog: dict[tuple[str, str, str], dict[str, str | None]] = {}
        for record in records if records is not None else cls._registry_application_records():
            name = cls._text_or_none(record.get("DisplayName"))
            if name is None:
                continue
            application = {
                "name": name,
                "bundle_id": None,
                "version": cls._text_or_none(record.get("DisplayVersion")),
                "path": cls._text_or_none(record.get("InstallLocation")),
                "launch_path": cls._display_icon_launch_path(record.get("DisplayIcon")),
            }
            key = ("", name.casefold(), (application["path"] or "").casefold())
            catalog.setdefault(key, application)
        return sorted(catalog.values(), key=lambda item: (
            item["name"].casefold() if item["name"] else "", item["path"] or "", item["version"] or ""
        ))

    @staticmethod
    def _text_or_none(value: Any) -> str | None:
        return value.strip() if isinstance(value, str) and value.strip() else None

    @staticmethod
    def _display_icon_launch_path(value: Any) -> str | None:
        """Return only an existing executable with no executable arguments.

        ``DisplayIcon`` commonly has an optional icon index (`,0`); that is
        metadata, not an application argument. Every other suffix is rejected.
        """
        if not isinstance(value, str):
            return None
        match = re.fullmatch(r'\s*"?(.+?\.exe)"?\s*(?:,\s*-?\d+)?\s*', value, re.IGNORECASE)
        if match is None:
            return None
        candidate = Path(match.group(1))
        if not candidate.is_absolute() or not candidate.is_file() or candidate.suffix.lower() != ".exe":
            return None
        return str(candidate.resolve())

    @staticmethod
    def _registry_application_records() -> list[dict[str, Any]]:
        try:
            import winreg
        except ImportError:
            return []
        locations = (
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Uninstall", 0),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Uninstall", winreg.KEY_WOW64_64KEY),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Uninstall", winreg.KEY_WOW64_32KEY),
        )
        records: list[dict[str, Any]] = []
        for hive, path, view in locations:
            try:
                root = winreg.OpenKey(hive, path, 0, winreg.KEY_READ | view)
            except OSError:
                continue
            with root:
                index = 0
                while True:
                    try:
                        key_name = winreg.EnumKey(root, index)
                    except OSError:
                        break
                    index += 1
                    try:
                        child = winreg.OpenKey(root, key_name)
                    except OSError:
                        continue
                    with child:
                        record: dict[str, Any] = {}
                        for field in ("DisplayName", "DisplayVersion", "InstallLocation", "DisplayIcon"):
                            try:
                                record[field] = winreg.QueryValueEx(child, field)[0]
                            except OSError:
                                pass
                        records.append(record)
        return records

    @classmethod
    def _ollama_models(cls) -> list[dict[str, Any]] | None:
        try:
            with urlopen(cls.OLLAMA_API_URL, timeout=0.5) as response:
                payload = json.load(response)
        except (OSError, TimeoutError, URLError, json.JSONDecodeError):
            return None
        return cls._normalise_ollama_models(payload)

    @staticmethod
    def _normalise_ollama_models(payload: Any) -> list[dict[str, Any]] | None:
        if not isinstance(payload, dict) or not isinstance(payload.get("models"), list):
            return None
        models: list[dict[str, Any]] = []
        for model in payload["models"]:
            if not isinstance(model, dict) or not isinstance(model.get("name"), str):
                continue
            details = model.get("details") if isinstance(model.get("details"), dict) else {}
            models.append({
                "name": model["name"], "size_bytes": model.get("size") if isinstance(model.get("size"), int) else None,
                "modified_at": model.get("modified_at") if isinstance(model.get("modified_at"), str) else None,
                "details": details,
            })
        return sorted(models, key=lambda model: model["name"])
