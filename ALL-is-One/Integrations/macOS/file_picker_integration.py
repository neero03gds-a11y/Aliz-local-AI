"""Explicit native macOS file/folder picker with an ephemeral result."""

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
class FilePickerResult:
    selected_paths: tuple[str, ...] = ()
    cancelled: bool = False
    reason: str | None = None


class MacOSFilePickerIntegration:
    ACTION = "macos.files.present_picker"
    CAPABILITY = "filesystem"
    SELECTION_KINDS = frozenset({"file", "folder", "either"})
    MAXIMUM_RESULTS = 20

    def __init__(
        self,
        *,
        attempt: Callable[[str, bool, int], FilePickerResult] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._attempt = attempt or self._present
        self._platform_name = platform_name or platform.system()

    def execute(self, action: ApprovedAction) -> tuple[ActionExecutionResult, FilePickerResult]:
        if self._platform_name != "Darwin":
            return self._execution(action, ActionExecutionStatus.NOT_EXECUTABLE, "macos_required"), FilePickerResult(reason="macos_required")
        if action.action != self.ACTION or action.capability != self.CAPABILITY:
            return self._execution(action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action"), FilePickerResult(reason="unsupported_approved_action")
        kind = action.parameters.get("selection_kind", "")
        multiple_value = action.parameters.get("allows_multiple", "")
        try:
            maximum = int(action.parameters.get("maximum_results", ""))
        except ValueError:
            maximum = 0
        if (
            kind not in self.SELECTION_KINDS
            or multiple_value not in ("true", "false")
            or not 1 <= maximum <= self.MAXIMUM_RESULTS
            or (multiple_value == "false" and maximum != 1)
        ):
            return self._execution(action, ActionExecutionStatus.NOT_EXECUTABLE, "invalid_picker_contract"), FilePickerResult(reason="invalid_picker_contract")
        result = self._attempt(kind, multiple_value == "true", maximum)
        if result.cancelled:
            return self._execution(action, ActionExecutionStatus.SUCCESS), FilePickerResult(cancelled=True)
        if result.reason is not None:
            return self._execution(action, ActionExecutionStatus.FAILED, result.reason), FilePickerResult(reason=result.reason)
        if not result.selected_paths or len(result.selected_paths) > maximum:
            return self._execution(action, ActionExecutionStatus.FAILED, "picker_result_mismatch"), FilePickerResult(reason="picker_result_mismatch")
        normalized: list[str] = []
        for value in result.selected_paths:
            path = Path(value)
            if not path.is_absolute() or not path.exists():
                return self._execution(action, ActionExecutionStatus.FAILED, "picker_result_mismatch"), FilePickerResult(reason="picker_result_mismatch")
            if kind == "file" and not path.is_file():
                return self._execution(action, ActionExecutionStatus.FAILED, "picker_result_mismatch"), FilePickerResult(reason="picker_result_mismatch")
            if kind == "folder" and not path.is_dir():
                return self._execution(action, ActionExecutionStatus.FAILED, "picker_result_mismatch"), FilePickerResult(reason="picker_result_mismatch")
            normalized.append(str(path.resolve()))
        if len(set(normalized)) != len(normalized):
            return self._execution(action, ActionExecutionStatus.FAILED, "picker_result_mismatch"), FilePickerResult(reason="picker_result_mismatch")
        return self._execution(action, ActionExecutionStatus.SUCCESS), FilePickerResult(tuple(normalized))

    @staticmethod
    def _present(kind: str, allows_multiple: bool, maximum: int) -> FilePickerResult:
        swift = shutil.which("swift")
        if swift is None:
            return FilePickerResult(reason="swift_unavailable")
        try:
            completed = subprocess.run(
                (
                    swift,
                    str(Path(__file__).with_suffix(".swift")),
                    kind,
                    "true" if allows_multiple else "false",
                    str(maximum),
                ),
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                check=False,
                timeout=300,
            )
            message = json.loads(completed.stdout)
        except (OSError, ValueError, subprocess.SubprocessError):
            return FilePickerResult(reason="native_picker_unavailable")
        if message.get("status") == "cancelled":
            return FilePickerResult(cancelled=True)
        paths = message.get("paths")
        if message.get("status") == "success" and isinstance(paths, list) and all(isinstance(item, str) for item in paths):
            return FilePickerResult(tuple(paths))
        return FilePickerResult(reason=str(message.get("reason") or "native_picker_failed"))

    @staticmethod
    def _execution(
        action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id, action.action, action.capability, action.parameters, status, reason,
        )
