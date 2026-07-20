"""
ALL-is-One macOS Discovery

Feladata:
- A futási környezet egyszeri feltérképezése.
- Nem módosít semmit.
- Nem használ shell parancsot, ha Pythonból is elérhető az információ.
"""

from __future__ import annotations

import getpass
import platform
import socket
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

import psutil


class MacOSDiscovery:
    """Egyszeri rendszerfeltérképezés."""

    def run(self) -> Dict[str, Any]:
        return {
            "identity": self.identity_info(),
            "platform": self.platform_info(),
            "hardware": self.hardware_info(),
            "software": self.software_info(),
            "runtime": self.runtime_info(),
            "network": self.network_info(),
            "filesystem": self.filesystem_info(),
            "ai": self.ai_info(),
            "devices": self.devices_info(),
        }

    # ------------------------------------------------------------------
    # Identity
    # ------------------------------------------------------------------

    def identity_info(self) -> Dict[str, Any]:
        return {
            "adapter": "macOS",
            "adapter_version": "0.1.0",
            "discovery_version": "1.0",
            "timestamp": datetime.now().isoformat(),
        }

    # ------------------------------------------------------------------
    # Platform
    # ------------------------------------------------------------------

    def platform_info(self) -> Dict[str, Any]:
        return {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "hostname": socket.gethostname(),
        }

    # ------------------------------------------------------------------
    # Hardware
    # ------------------------------------------------------------------

    def hardware_info(self) -> Dict[str, Any]:
        return {}

    # ------------------------------------------------------------------
    # Software
    # ------------------------------------------------------------------

    def software_info(self) -> Dict[str, Any]:
        return {
            "python": self.python_info(),
        }

    def python_info(self) -> Dict[str, Any]:
        return {
            "version": platform.python_version(),
            "implementation": platform.python_implementation(),
            "executable": sys.executable,
        }

    # ------------------------------------------------------------------
    # Runtime
    # ------------------------------------------------------------------

    def runtime_info(self) -> Dict[str, Any]:
        home = Path.home()

        return {
            "username": getpass.getuser(),
            "home": str(home),
            "cwd": str(Path.cwd()),
        }

    # ------------------------------------------------------------------
    # Filesystem
    # ------------------------------------------------------------------

    def filesystem_info(self) -> Dict[str, Any]:
        home = Path.home()

        return {
            "home_exists": home.exists(),
            "home_writable": home.is_dir(),
        }

    # ------------------------------------------------------------------
    # Network
    # ------------------------------------------------------------------

    def network_info(self) -> Dict[str, Any]:
        hostname = socket.gethostname()

        fqdn = socket.getfqdn(hostname)

        if fqdn.endswith(".ip6.arpa") or fqdn == hostname:
            fqdn = None

        return {
            "hostname": hostname,
            "fqdn": fqdn,
        }

    # ------------------------------------------------------------------
    # AI
    # ------------------------------------------------------------------

    def ai_info(self) -> Dict[str, Any]:
        return {}

    # ------------------------------------------------------------------
    # Devices
    # ------------------------------------------------------------------

    def devices_info(self) -> Dict[str, Any]:
        return {}