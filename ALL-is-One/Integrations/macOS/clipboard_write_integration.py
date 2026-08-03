"""One bounded, snapshot-bound macOS text clipboard write."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


@dataclass(frozen=True, slots=True)
class ClipboardWriteResult:
    change_count: int | None = None
    byte_count: int = 0
    reason: str | None = None


class MacOSClipboardWriteIntegration:
    ACTION = "macos.clipboard.write_text"
    CAPABILITY = "clipboard"
    MAXIMUM_BYTES = 65_536

    def __init__(
        self,
        *,
        attempt: Callable[[int, bytes], ClipboardWriteResult] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._attempt = attempt or self._write_text
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction, *, text: str) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "macos_required")
        if approved_action.action != self.ACTION or approved_action.capability != self.CAPABILITY:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action")
        encoded = text.encode("utf-8")
        try:
            expected_change_count = int(approved_action.parameters.get("expected_change_count", ""))
            expected_bytes = int(approved_action.parameters.get("payload_bytes", ""))
        except ValueError:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "invalid_write_contract")
        if (
            expected_change_count < 0
            or expected_bytes != len(encoded)
            or len(encoded) > self.MAXIMUM_BYTES
            or approved_action.parameters.get("payload_sha256") != sha256(encoded).hexdigest()
        ):
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "payload_evidence_mismatch")
        outcome = self._attempt(expected_change_count, encoded)
        if outcome.reason is not None:
            return self._result(approved_action, ActionExecutionStatus.FAILED, outcome.reason)
        if outcome.change_count is None or outcome.byte_count != len(encoded):
            return self._result(approved_action, ActionExecutionStatus.FAILED, "clipboard_result_mismatch")
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    @staticmethod
    def _write_text(expected_change_count: int, payload: bytes) -> ClipboardWriteResult:
        swift = shutil.which("swift")
        if swift is None:
            return ClipboardWriteResult(reason="swift_unavailable")
        try:
            completed = subprocess.run(
                (swift, str(Path(__file__).with_suffix(".swift")), str(expected_change_count), str(len(payload))),
                input=payload,
                capture_output=True,
                check=False,
                timeout=20,
            )
            message = json.loads(completed.stdout.decode("utf-8"))
        except (OSError, UnicodeDecodeError, ValueError, subprocess.SubprocessError):
            return ClipboardWriteResult(reason="native_clipboard_write_unavailable")
        if message.get("status") == "success":
            return ClipboardWriteResult(
                change_count=int(message["change_count"]),
                byte_count=int(message["bytes"]),
            )
        return ClipboardWriteResult(reason=str(message.get("reason") or "clipboard_write_failed"))

    @staticmethod
    def _result(
        action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id, action.action, action.capability, action.parameters, status, reason,
        )
