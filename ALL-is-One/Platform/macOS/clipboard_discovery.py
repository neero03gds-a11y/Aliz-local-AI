"""One-shot macOS clipboard metadata discovery without payload access."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from Platform.clipboard import ClipboardMetadataSnapshot


class MacOSClipboardDiscovery:
    def __init__(self, swift_binary: str | None = None, runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner

    def discover(self) -> ClipboardMetadataSnapshot:
        if platform.system() != "Darwin" or self._swift_binary is None:
            raise RuntimeError("macOS clipboard metadata discovery is unavailable.")
        completed = self._runner(
            [self._swift_binary, str(Path(__file__).with_suffix(".swift"))],
            stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, timeout=20,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or "macOS clipboard metadata discovery failed.")
        try:
            return self.from_message(json.loads(completed.stdout))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError("macOS clipboard metadata discovery returned invalid facts.") from error

    @staticmethod
    def from_message(message: dict[str, Any]) -> ClipboardMetadataSnapshot:
        if message.get("status") != "success" or message.get("reads_content") is not False:
            raise ValueError("The native helper did not return content-free clipboard metadata.")
        categories = tuple(str(item) for item in message["categories"])
        return ClipboardMetadataSnapshot(
            "macos", datetime.fromisoformat(str(message["observed_at"]).replace("Z", "+00:00")),
            int(message["change_count"]), categories, bool(message["has_content"]),
            str(message["source"]), False,
        )
