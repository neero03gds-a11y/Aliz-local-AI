"""Bounded, explicit Linux clipboard text write."""

from __future__ import annotations

import platform
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.Linux.clipboard_discovery import LinuxClipboardDiscovery


@dataclass(frozen=True, slots=True)
class LinuxClipboardWriteResult:
    byte_count: int = 0
    reason: str | None = None


class LinuxClipboardWriteIntegration:
    ACTION = "linux.clipboard.write_text"
    CAPABILITY = "clipboard"
    MAXIMUM_BYTES = 65_536

    def __init__(self, *, attempt: Callable[[bytes], LinuxClipboardWriteResult] | None = None, metadata_reader: Callable[[], ClipboardMetadataSnapshot] | None = None, platform_name: str | None = None, xclip_path: str | None = None) -> None:
        self._xclip_path = xclip_path if xclip_path is not None else shutil.which("xclip")
        self._attempt = attempt or self._write_text
        self._metadata_reader = metadata_reader or LinuxClipboardDiscovery().discover
        self._platform_name = platform_name or platform.system()

    def execute(self, action: ApprovedAction, *, text: str) -> ActionExecutionResult:
        if self._platform_name != "Linux" or not self._xclip_path:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "x11_xclip_required")
        if action.action != self.ACTION or action.capability != self.CAPABILITY:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action")
        encoded = text.encode("utf-8")
        try:
            expected_bytes = int(action.parameters.get("payload_bytes", ""))
            expected_change = int(action.parameters.get("expected_change_count", ""))
        except ValueError: return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "invalid_write_contract")
        if expected_bytes != len(encoded) or len(encoded) > self.MAXIMUM_BYTES or action.parameters.get("payload_sha256") != sha256(encoded).hexdigest():
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "payload_evidence_mismatch")
        try:
            if self._metadata_reader().change_count != expected_change:
                return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "clipboard_changed")
        except RuntimeError:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "clipboard_metadata_unavailable")
        outcome = self._attempt(encoded)
        if outcome.reason is not None:
            return self._result(action, ActionExecutionStatus.FAILED, outcome.reason)
        if outcome.byte_count != len(encoded):
            return self._result(action, ActionExecutionStatus.FAILED, "clipboard_result_mismatch")
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _write_text(self, payload: bytes) -> LinuxClipboardWriteResult:
        try:
            completed = subprocess.run(
                (self._xclip_path or "", "-selection", "clipboard", "-in"), input=payload,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False, timeout=10,
            )
        except (OSError, subprocess.SubprocessError):
            return LinuxClipboardWriteResult(reason="clipboard_write_unavailable")
        return LinuxClipboardWriteResult(len(payload)) if completed.returncode == 0 else LinuxClipboardWriteResult(reason="clipboard_write_failed")

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
