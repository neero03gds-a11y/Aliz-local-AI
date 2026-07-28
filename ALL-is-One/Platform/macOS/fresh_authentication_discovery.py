"""Read-only discovery of macOS's LocalAuthentication framework presence."""

from __future__ import annotations

from pathlib import Path


class MacOSFreshAuthenticationDiscovery:
    """Report a native capability fact; do not invoke any authentication UI."""

    def __init__(self, framework_path: str | Path = "/System/Library/Frameworks/LocalAuthentication.framework") -> None:
        self._framework_path = Path(framework_path)

    def discover(self) -> dict[str, object]:
        return {
            "available": self._framework_path.is_dir(),
            "status": "discovered_only",
            "native_ui_started": False,
            "biometric_data_read": False,
            "password_read": False,
        }
