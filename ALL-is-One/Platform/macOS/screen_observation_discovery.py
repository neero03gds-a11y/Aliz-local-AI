"""Prompt-free macOS Screen Recording permission discovery."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from Platform.screen_observation import ScreenObservationCapabilitySnapshot


class MacOSScreenObservationDiscovery:
    def __init__(
        self,
        swift_binary: str | None = None,
        runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run,
    ) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner

    def discover(self) -> ScreenObservationCapabilitySnapshot:
        if platform.system() != "Darwin":
            raise RuntimeError("Screen-observation discovery is available only on macOS.")
        if self._swift_binary is None:
            raise RuntimeError("Swift is required for macOS screen-observation discovery.")
        completed = self._runner(
            [self._swift_binary, str(Path(__file__).with_suffix(".swift"))],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
            timeout=20,
        )
        if completed.returncode != 0:
            raise RuntimeError(
                completed.stderr.strip()
                or completed.stdout.strip()
                or "macOS screen-observation discovery failed."
            )
        try:
            return self.from_message(json.loads(completed.stdout))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError("macOS screen-observation discovery returned invalid facts.") from error

    @staticmethod
    def from_message(message: dict[str, Any]) -> ScreenObservationCapabilitySnapshot:
        if (
            message.get("status") != "success"
            or message.get("reads_content") is not False
            or message.get("prompt_started") is not False
        ):
            raise ValueError("The native helper did not return a content-free success result.")
        return ScreenObservationCapabilitySnapshot(
            platform_id="macos",
            observed_at=datetime.fromisoformat(str(message["observed_at"]).replace("Z", "+00:00")),
            framework_available=bool(message["framework_available"]),
            screen_recording_authorized=bool(message["screen_recording_authorized"]),
            reads_content=False,
            prompt_started=False,
            source=str(message["source"]),
        )
