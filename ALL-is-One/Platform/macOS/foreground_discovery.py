"""One-shot, content-free macOS foreground application discovery."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from Platform.foreground import ForegroundApplicationSnapshot, ForegroundWindowFact


class MacOSForegroundDiscovery:
    def __init__(
        self,
        swift_binary: str | None = None,
        runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run,
    ) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner

    def read(self) -> ForegroundApplicationSnapshot:
        if platform.system() != "Darwin":
            raise RuntimeError("Foreground application discovery is available only on macOS.")
        if self._swift_binary is None:
            raise RuntimeError("Swift is required for macOS foreground application discovery.")
        completed = self._runner(
            [self._swift_binary, str(Path(__file__).with_suffix(".swift"))],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            check=False,
            timeout=20,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or completed.stdout.strip() or "macOS foreground discovery failed.")
        try:
            return self.from_message(json.loads(completed.stdout))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError("macOS foreground discovery returned invalid facts.") from error

    @staticmethod
    def from_message(message: dict[str, Any]) -> ForegroundApplicationSnapshot:
        if message.get("status") != "success" or message.get("reads_window_content") is not False:
            raise ValueError("The native helper did not return a content-free success result.")
        application = message["application"]
        window_data = message.get("frontmost_window")
        window = None
        if isinstance(window_data, dict):
            window = ForegroundWindowFact(
                window_id=int(window_data["window_id"]),
                owner_pid=int(window_data["owner_pid"]),
                x=float(window_data["x"]),
                y=float(window_data["y"]),
                width=float(window_data["width"]),
                height=float(window_data["height"]),
                onscreen=bool(window_data["onscreen"]),
            )
        return ForegroundApplicationSnapshot(
            platform_id="macos",
            observed_at=datetime.fromisoformat(str(message["observed_at"]).replace("Z", "+00:00")),
            pid=int(application["pid"]),
            name=str(application["name"]),
            bundle_identifier=str(application["bundle_identifier"]) if application.get("bundle_identifier") else None,
            activation_policy=str(application["activation_policy"]),
            frontmost_window=window,
            source=str(message["source"]),
            reads_window_content=False,
        )
