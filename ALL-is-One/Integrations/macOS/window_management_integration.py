"""Exact-snapshot macOS window minimization and restoration."""

from __future__ import annotations

import platform
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSWindowManagementIntegration:
    MINIMIZE = "macos.window.minimize"
    RESTORE = "macos.window.restore"
    SET_BOUNDS = "macos.window.set_bounds"
    ENTER_FULLSCREEN = "macos.window.enter_fullscreen"
    EXIT_FULLSCREEN = "macos.window.exit_fullscreen"
    _PARAMETERS = ("owner_pid", "window_id", "x", "y", "width", "height")
    _TARGET_BOUNDS = ("target_x", "target_y", "target_width", "target_height")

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
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "macOS Accessibility window control is unavailable.")
        try:
            command = self._command_for(approved_action)
            self._runner(command)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def _command_for(self, approved_action: ApprovedAction) -> tuple[str, ...]:
        if approved_action.capability != "window_management":
            raise ValueError("The approved action capability does not match window management.")
        operations = {
            self.MINIMIZE: "minimize",
            self.RESTORE: "restore",
            self.SET_BOUNDS: "set_bounds",
            self.ENTER_FULLSCREEN: "enter_fullscreen",
            self.EXIT_FULLSCREEN: "exit_fullscreen",
        }
        operation = operations.get(approved_action.action)
        if operation is None:
            raise ValueError("The approved action is not a supported macOS window operation.")
        values = tuple(str(approved_action.parameters.get(name, "")).strip() for name in self._PARAMETERS)
        if any(not value for value in values):
            raise ValueError("Window management requires one exact discovered window snapshot.")
        owner_pid, window_id = values[:2]
        if int(owner_pid) <= 0 or int(window_id) <= 0:
            raise ValueError("Window identifiers must be positive integers.")
        for value in values[2:]:
            float(value)
        target_values: tuple[str, ...] = ()
        if approved_action.action == self.SET_BOUNDS:
            target_values = tuple(
                str(approved_action.parameters.get(name, "")).strip() for name in self._TARGET_BOUNDS
            )
            if any(not value for value in target_values):
                raise ValueError("Window bounds require one exact target rectangle.")
            target_x, target_y, target_width, target_height = map(float, target_values)
            if target_width <= 0 or target_height <= 0:
                raise ValueError("Target window dimensions must be positive.")
            if any(abs(value) > 100_000 for value in (target_x, target_y, target_width, target_height)):
                raise ValueError("Target window bounds exceed the supported safety limit.")
        return (
            self._swift_binary,
            str(Path(__file__).with_suffix(".swift")),
            operation,
            *values,
            *target_values,
        )

    @staticmethod
    def _run(command: tuple[str, ...]) -> None:
        subprocess.run(command, check=True, shell=False, stdin=subprocess.DEVNULL, timeout=20)

    @staticmethod
    def _result(approved_action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(
            approved_action.id, approved_action.action, approved_action.capability,
            approved_action.parameters, status, reason,
        )
