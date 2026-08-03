"""Prompt-free macOS productivity application readiness discovery."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import Any

from Platform.productivity import ProductivityCapabilitySnapshot, ProductivityServiceCapability


class MacOSProductivityDiscovery:
    def __init__(self, swift_binary: str | None = None, runner: Callable[..., subprocess.CompletedProcess[str]] = subprocess.run) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner

    def discover(self) -> ProductivityCapabilitySnapshot:
        if platform.system() != "Darwin" or self._swift_binary is None:
            raise RuntimeError("macOS productivity discovery is unavailable.")
        completed = self._runner(
            [self._swift_binary, str(Path(__file__).with_suffix(".swift"))],
            stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, timeout=20,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or "macOS productivity discovery failed.")
        try:
            return self.from_message(json.loads(completed.stdout))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RuntimeError("macOS productivity discovery returned invalid facts.") from error

    @staticmethod
    def from_message(message: dict[str, Any]) -> ProductivityCapabilitySnapshot:
        if (
            message.get("status") != "success"
            or message.get("prompt_started") is not False
            or message.get("reads_content") is not False
        ):
            raise ValueError("The native helper did not return prompt-free, content-free facts.")
        raw_services = message["services"]
        if not isinstance(raw_services, list):
            raise TypeError("Productivity services must be a list.")
        services = tuple(
            ProductivityServiceCapability(
                service_id=str(item["service_id"]),
                framework_available=bool(item["framework_available"]),
                application_available=bool(item["application_available"]),
                authorization_status=str(item["authorization_status"]),
            )
            for item in raw_services
        )
        return ProductivityCapabilitySnapshot(
            platform_id="macos",
            observed_at=datetime.fromisoformat(str(message["observed_at"]).replace("Z", "+00:00")),
            services=services,
            reads_content=False,
            prompt_started=False,
            source=str(message["source"]),
        )
