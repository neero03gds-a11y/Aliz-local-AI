"""One bounded macOS text clipboard read with a non-persistent return value."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


@dataclass(frozen=True, slots=True)
class ClipboardReadResult:
    text: str | None = None
    byte_count: int = 0
    change_count: int | None = None
    reason: str | None = None


class MacOSClipboardReadIntegration:
    ACTION = "macos.clipboard.read_text"
    CAPABILITY = "clipboard"
    MAXIMUM_BYTES = 65_536

    def __init__(
        self,
        *,
        attempt: Callable[[int, int], ClipboardReadResult] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._attempt = attempt or self._read_text
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> tuple[ActionExecutionResult, ClipboardReadResult]:
        if self._platform_name != "Darwin":
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "macos_required"), ClipboardReadResult(reason="macos_required")
        if approved_action.action != self.ACTION or approved_action.capability != self.CAPABILITY:
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action"), ClipboardReadResult(reason="unsupported_approved_action")
        try:
            change_count = int(approved_action.parameters.get("expected_change_count", ""))
            maximum_bytes = int(approved_action.parameters.get("maximum_bytes", ""))
        except ValueError:
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "invalid_read_contract"), ClipboardReadResult(reason="invalid_read_contract")
        if change_count < 0 or not 0 < maximum_bytes <= self.MAXIMUM_BYTES:
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "invalid_read_contract"), ClipboardReadResult(reason="invalid_read_contract")
        outcome = self._attempt(change_count, maximum_bytes)
        if outcome.text is not None:
            actual_bytes = len(outcome.text.encode("utf-8"))
            if (
                outcome.change_count != change_count
                or outcome.byte_count != actual_bytes
                or actual_bytes > maximum_bytes
            ):
                return self._execution(approved_action, ActionExecutionStatus.FAILED, "clipboard_result_mismatch"), ClipboardReadResult(reason="clipboard_result_mismatch")
            return self._execution(approved_action, ActionExecutionStatus.SUCCESS), outcome
        return self._execution(approved_action, ActionExecutionStatus.FAILED, outcome.reason or "clipboard_read_failed"), ClipboardReadResult(reason=outcome.reason or "clipboard_read_failed")

    @staticmethod
    def _read_text(change_count: int, maximum_bytes: int) -> ClipboardReadResult:
        swift = shutil.which("swift")
        if swift is None:
            return ClipboardReadResult(reason="swift_unavailable")
        try:
            completed = subprocess.run(
                (swift, str(Path(__file__).with_suffix(".swift")), str(change_count), str(maximum_bytes)),
                stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, timeout=20,
            )
            message = json.loads(completed.stdout)
        except (OSError, ValueError, subprocess.SubprocessError):
            return ClipboardReadResult(reason="native_clipboard_read_unavailable")
        if message.get("status") == "success" and isinstance(message.get("text"), str):
            return ClipboardReadResult(
                text=message["text"], byte_count=int(message["bytes"]),
                change_count=int(message["change_count"]),
            )
        return ClipboardReadResult(reason=str(message.get("reason") or "clipboard_read_failed"))

    @staticmethod
    def _execution(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
