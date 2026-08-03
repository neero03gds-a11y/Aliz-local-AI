"""Read-only discovery of the macOS Accessibility control boundary."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from Platform.accessibility import AccessibilityCapabilitySnapshot


class MacOSAccessibilityDiscovery:
    def __init__(
        self,
        swift_binary: str | None = None,
        runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run,
    ) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner

    def discover(self) -> AccessibilityCapabilitySnapshot:
        if platform.system() != "Darwin":
            raise RuntimeError("Accessibility discovery is available only on macOS.")
        if self._swift_binary is None:
            raise RuntimeError("Swift is required for macOS accessibility discovery.")
        completed = self._runner(
            [self._swift_binary, str(Path(__file__).with_suffix(".swift"))],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
            timeout=20,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or completed.stdout.strip() or "macOS accessibility discovery failed.")
        try:
            return self.from_message(json.loads(completed.stdout))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError("macOS accessibility discovery returned invalid facts.") from error

    @staticmethod
    def from_message(message: dict[str, Any]) -> AccessibilityCapabilitySnapshot:
        if message.get("status") != "success" or message.get("prompt_started") is not False:
            raise ValueError("The native helper did not return a read-only success result.")
        return AccessibilityCapabilitySnapshot(
            platform_id="macos",
            observed_at=datetime.fromisoformat(str(message["observed_at"]).replace("Z", "+00:00")),
            framework_available=bool(message["framework_available"]),
            process_trusted=bool(message["process_trusted"]),
            prompt_started=False,
            source=str(message["source"]),
        )
