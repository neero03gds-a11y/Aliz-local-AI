"""Prompt-free macOS local-notification readiness discovery."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from Platform.notification import NotificationCapabilitySnapshot


class MacOSNotificationDiscovery:
    def __init__(self, swift_binary: str | None = None, runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner

    def discover(self) -> NotificationCapabilitySnapshot:
        if platform.system() != "Darwin" or self._swift_binary is None:
            raise RuntimeError("macOS notification discovery is unavailable.")
        completed = self._runner(
            [self._swift_binary, str(Path(__file__).with_suffix(".swift"))],
            stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, timeout=20,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or "macOS notification discovery failed.")
        try:
            return self.from_message(json.loads(completed.stdout))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError("macOS notification discovery returned invalid facts.") from error

    @staticmethod
    def from_message(message: dict[str, Any]) -> NotificationCapabilitySnapshot:
        if message.get("status") != "success" or message.get("prompt_started") is not False:
            raise ValueError("The native helper did not return prompt-free notification facts.")
        return NotificationCapabilitySnapshot(
            "macos", datetime.fromisoformat(str(message["observed_at"]).replace("Z", "+00:00")),
            bool(message["framework_available"]), bool(message["host_app_bundle_available"]),
            str(message["authorization_status"]), False,
            str(message["source"]),
        )
