"""Exact-identity normal macOS application termination."""

from __future__ import annotations

import platform
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSApplicationLifecycleIntegration:
    QUIT = "macos.application.quit"

    def __init__(
        self,
        *,
        swift_binary: str | None = None,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._runner = runner or self._run
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin" or self._swift_binary is None:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "macOS application lifecycle is unavailable.")
        try:
            command = self._command_for(approved_action)
            self._runner(command)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def _command_for(self, approved_action: ApprovedAction) -> tuple[str, ...]:
        if approved_action.action != self.QUIT or approved_action.capability != "applications":
            raise ValueError("The approved action does not match normal macOS application termination.")
        pid = str(approved_action.parameters.get("owner_pid", "")).strip()
        bundle_identifier = str(approved_action.parameters.get("bundle_identifier", "")).strip()
        if not pid or not bundle_identifier or int(pid) <= 0:
            raise ValueError("Application quit requires an exact positive PID and bundle identifier.")
        return (self._swift_binary, str(Path(__file__).with_suffix(".swift")), pid, bundle_identifier)

    @staticmethod
    def _run(command: tuple[str, ...]) -> None:
        subprocess.run(command, check=True, shell=False, stdin=subprocess.DEVNULL, timeout=20)

    @staticmethod
    def _result(approved_action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(
            approved_action.id, approved_action.action, approved_action.capability,
            approved_action.parameters, status, reason,
        )
