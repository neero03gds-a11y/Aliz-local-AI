"""Discovery-only Linux fresh-authentication readiness."""

from __future__ import annotations

import platform
from pathlib import Path


class LinuxFreshAuthenticationDiscovery:
    """Report native capability facts without prompting or reading credentials."""

    _AGENT_NAMES = frozenset({"lxqt-policykit-agent", "polkit-gnome-authentication-agent-1", "polkit-kde-authentication-agent-1"})
    _AGENT_COMM_NAMES = frozenset(name[:15] for name in _AGENT_NAMES)

    def discover(self) -> dict[str, object]:
        if platform.system() != "Linux":
            raise RuntimeError("Linux authentication discovery can run only on Linux.")
        polkit = any(path.is_file() for path in (Path("/usr/bin/pkcheck"), Path("/usr/lib/polkit-1/polkitd")))
        pam = Path("/etc/pam.d").is_dir() and any(Path("/lib").glob("*/libpam.so.*"))
        agent = self._desktop_agent_present()
        return {
            "available": bool(polkit and agent),
            "mechanism": "polkit" if polkit else None,
            "status": "discovered_only",
            "execution_enabled": False,
            "reason": "discovery_only",
            "polkit_available": polkit,
            "pam_integration_available": pam,
            "desktop_authentication_agent_present": agent,
            "interactive_system_authentication_ready": bool(polkit and agent),
            "native_ui_started": False,
            "biometric_data_read": False,
            "password_read": False,
            "credential_collected": False,
        }

    @classmethod
    def _desktop_agent_present(cls, proc_root: Path = Path("/proc")) -> bool:
        for entry in proc_root.iterdir():
            if not entry.name.isdigit():
                continue
            try:
                name = (entry / "comm").read_text(encoding="utf-8").strip()
            except OSError:
                continue
            if name in cls._AGENT_COMM_NAMES:
                return True
        return False
