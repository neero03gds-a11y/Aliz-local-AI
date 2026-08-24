"""Read-only Linux host discovery for the platform adapter."""

from __future__ import annotations

import configparser
import getpass
import importlib.metadata
import os
import platform
import shutil
import shlex
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import psutil

from Platform.Linux.ai_voice_discovery import LinuxAIVoiceCapabilityDiscovery


class LinuxDiscovery:
    """Collect a bounded, JSON-serialisable snapshot without commands."""

    ADAPTER_VERSION = "0.1.0"
    _KNOWN_TOOLS = {
        "git": ("git", "version_control"),
        "vscode": ("code", "editor"),
        "ripgrep": ("rg", "search"),
        "docker": ("docker", "container_runtime"),
        "python": ("python3", "python_runtime"),
        "node": ("node", "javascript_runtime"),
        "npm": ("npm", "javascript_package_manager"),
        "gcc": ("gcc", "c_compiler"),
        "ollama": ("ollama", "local_ai_runtime"),
    }

    def __init__(self, *, communication_discovery: LinuxAIVoiceCapabilityDiscovery | None = None) -> None:
        # Keep adapter construction side-effect free and cross-platform testable.
        # Native Linux guards are evaluated only when communication discovery
        # is actually requested.
        self._communication_discovery = communication_discovery

    def run(self) -> dict[str, Any]:
        home = Path.home()
        boot_timestamp = self._safe(psutil.boot_time)
        memory = self._safe(psutil.virtual_memory)
        swap = self._safe(psutil.swap_memory)
        frequency = self._safe(psutil.cpu_freq)
        process_ids = self._safe(psutil.pids)
        communication = self._communication().describe()
        return {
            "identity": {
                "adapter": "Linux",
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
                "distribution": self._distribution_info(),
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
                "session": self._session_info(),
                "python": {"version": platform.python_version(), "executable": sys.executable},
            },
            "filesystem": self._filesystem_info(home),
            "network": self._network_info(),
            "ai": communication["ai"],
            "voice": communication["voice"],
            "devices": self._devices_info(),
        }

    def discover_local_ai_capability(self) -> dict[str, object]:
        return self._communication().local_ai_snapshot().to_dict()

    def discover_speech_capability(self) -> dict[str, object]:
        return self._communication().speech_snapshot().to_dict()

    def _communication(self) -> LinuxAIVoiceCapabilityDiscovery:
        if self._communication_discovery is None:
            self._communication_discovery = LinuxAIVoiceCapabilityDiscovery(platform_name=platform.system())
        return self._communication_discovery

    def _software_info(self) -> dict[str, Any]:
        applications = self._application_catalog()
        return {
            "python": {
                "version": platform.python_version(),
                "implementation": platform.python_implementation(),
                "executable": sys.executable,
            },
            "package_count": sum(1 for _ in importlib.metadata.distributions()),
            "tool_catalog": self._tool_catalog(),
            "application_catalog": applications,
            "applications": [application["name"] for application in applications],
        }

    @staticmethod
    def _session_info() -> dict[str, str | None]:
        return {
            "desktop": os.environ.get("XDG_CURRENT_DESKTOP") or None,
            "name": os.environ.get("DESKTOP_SESSION") or None,
            "type": os.environ.get("XDG_SESSION_TYPE") or None,
            "display": os.environ.get("DISPLAY") or None,
            "wayland_display": os.environ.get("WAYLAND_DISPLAY") or None,
        }

    @staticmethod
    def _distribution_info(path: Path = Path("/etc/os-release")) -> dict[str, str | None]:
        values: dict[str, str] = {}
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            lines = []
        for line in lines:
            if not line or line.lstrip().startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key] = value.strip().strip('"').strip("'")
        return {
            "id": values.get("ID"),
            "name": values.get("NAME"),
            "pretty_name": values.get("PRETTY_NAME"),
            "version_id": values.get("VERSION_ID"),
        }

    @classmethod
    def _tool_catalog(
        cls, which: Callable[[str], str | None] = shutil.which
    ) -> dict[str, dict[str, str | bool]]:
        return {
            identifier: {
                "command": command,
                "role": role,
                "available": which(command) is not None,
            }
            for identifier, (command, role) in cls._KNOWN_TOOLS.items()
        }

    @classmethod
    def _application_catalog(
        cls, roots: tuple[Path, ...] | None = None
    ) -> list[dict[str, str | None]]:
        """Read visible desktop-entry metadata without executing its command."""
        if roots is None:
            roots = (
                Path.home() / ".local/share/applications",
                Path("/usr/local/share/applications"),
                Path("/usr/share/applications"),
            )
        catalog: dict[str, dict[str, str | None]] = {}
        for root in roots:
            try:
                entries = sorted(root.glob("*.desktop"))
            except OSError:
                continue
            for entry in entries:
                application = cls._read_desktop_entry(entry)
                if application is not None:
                    catalog.setdefault(entry.name.casefold(), application)
        return sorted(
            catalog.values(),
            key=lambda item: ((item["name"] or "").casefold(), item["path"] or ""),
        )

    @staticmethod
    def _read_desktop_entry(path: Path) -> dict[str, str | None] | None:
        parser = configparser.ConfigParser(interpolation=None, strict=False)
        parser.optionxform = str
        try:
            with path.open(encoding="utf-8") as source:
                parser.read_file(source)
            section = parser["Desktop Entry"]
        except (OSError, UnicodeError, configparser.Error, KeyError):
            return None
        if section.get("Type") != "Application":
            return None
        try:
            hidden = section.getboolean("Hidden", fallback=False)
            no_display = section.getboolean("NoDisplay", fallback=False)
        except ValueError:
            return None
        if hidden or no_display:
            return None
        name = section.get("Name", "").strip()
        if not name:
            return None
        return {
            "name": name,
            "bundle_id": path.name,
            "version": section.get("X-AppImage-Version") or None,
            "path": str(path.resolve()),
            "launch_path": LinuxDiscovery._direct_launch_path(section.get("Exec", "")),
        }

    @staticmethod
    def _direct_launch_path(exec_line: str) -> str | None:
        """Resolve only a direct executable token; ignore arguments and field codes."""
        try:
            tokens = shlex.split(exec_line, posix=True)
        except ValueError:
            return None
        if not tokens or tokens[0] in {"env", "sh", "bash", "dash", "zsh"}:
            return None
        command = Path(tokens[0])
        resolved = str(command.resolve()) if command.is_absolute() and command.is_file() else shutil.which(tokens[0])
        if resolved is None:
            return None
        candidate = Path(resolved)
        return str(candidate.resolve()) if candidate.is_file() and os.access(candidate, os.X_OK) else None

    @staticmethod
    def _filesystem_info(home: Path) -> dict[str, Any]:
        return {
            "home": str(home),
            "home_exists": home.exists(),
            "home_writable": os.access(home, os.W_OK),
            "mounts": LinuxDiscovery._mounts(),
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

    @staticmethod
    def _network_info() -> dict[str, Any]:
        hostname = socket.gethostname()
        fqdn = socket.getfqdn(hostname)
        return {
            "hostname": hostname,
            "fqdn": None if fqdn == hostname or fqdn.endswith(".ip6.arpa") else fqdn,
            "interfaces": LinuxDiscovery._interfaces(),
        }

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
                    {
                        "family": str(address.family),
                        "address": address.address,
                        "netmask": address.netmask,
                        "broadcast": address.broadcast,
                    }
                    for address in values
                ],
            }
            for name, values in addresses.items()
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
                    {
                        "label": item.label or None,
                        "current_celsius": item.current,
                        "high_celsius": item.high or None,
                        "critical_celsius": item.critical or None,
                    }
                    for item in entries
                ]
                for name, entries in temperatures.items()
            },
        }

    @staticmethod
    def _safe(function: Callable[[], Any]) -> Any:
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
