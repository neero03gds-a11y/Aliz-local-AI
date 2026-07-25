"""Narrow Windows visual-use Integration for already consumed Core actions."""

from __future__ import annotations

import os
import platform
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class WindowsUseIntegration:
    """Execute only fixed Windows visual operations for an ApprovedAction.

    This is deliberately not a terminal-command facility.
    It accepts only an already-consumed Core action and fixed target parameters.
    """

    APPLICATION_OPEN = "windows.application.open"
    EXPLORER_REVEAL = "windows.explorer.reveal"
    DOCUMENT_OPEN = "windows.document.open"
    _EXECUTABLE_SUFFIXES = frozenset({
        ".bat", ".cmd", ".com", ".exe", ".jar", ".js", ".lnk", ".msi",
        ".ps1", ".reg", ".scr", ".vbe", ".vbs",
    })

    def __init__(
        self,
        *,
        application_launcher: Callable[[Path], None] | None = None,
        explorer_revealer: Callable[[Path], None] | None = None,
        document_opener: Callable[[Path], None] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._application_launcher = application_launcher or self._launch_application
        self._explorer_revealer = explorer_revealer or self._reveal_in_explorer
        self._document_opener = document_opener or self._open_with_default_application
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Windows":
            return self._result(
                approved_action, ActionExecutionStatus.NOT_EXECUTABLE,
                "Windows Use Integration is available only on Windows.",
            )
        try:
            operation, target = self._operation_for(approved_action)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        try:
            if operation == self.APPLICATION_OPEN:
                self._application_launcher(target)
            elif operation == self.EXPLORER_REVEAL:
                self._explorer_revealer(target)
            else:
                self._document_opener(target)
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    @classmethod
    def _operation_for(cls, approved_action: ApprovedAction) -> tuple[str, Path]:
        if approved_action.action == cls.APPLICATION_OPEN:
            cls._require_capability(approved_action, "applications")
            application = cls._existing_absolute_path(approved_action.parameters, "application_path")
            if not application.is_file() or application.suffix.lower() != ".exe":
                raise ValueError("The approved application must be an existing absolute .exe file.")
            return approved_action.action, application
        cls._require_capability(approved_action, "filesystem")
        target = cls._existing_absolute_path(approved_action.parameters, "target_path")
        if approved_action.action == cls.EXPLORER_REVEAL:
            return approved_action.action, target
        if approved_action.action == cls.DOCUMENT_OPEN:
            if not target.is_file() or not cls.is_document_target(target):
                raise ValueError("The approved target must be an existing non-executable document file.")
            return approved_action.action, target
        raise ValueError("The approved action is not supported by Windows Use Integration.")

    @classmethod
    def is_document_target(cls, target: Path) -> bool:
        return target.suffix.lower() not in cls._EXECUTABLE_SUFFIXES

    @staticmethod
    def _require_capability(approved_action: ApprovedAction, expected: str) -> None:
        if approved_action.capability != expected:
            raise ValueError("The approved action capability does not match this Windows operation.")

    @staticmethod
    def _existing_absolute_path(parameters: object, key: str) -> Path:
        value = getattr(parameters, "get")(key)
        if not value:
            raise ValueError(f"The approved action is missing '{key}'.")
        candidate = Path(value)
        if not candidate.is_absolute() or not candidate.exists():
            raise ValueError(f"The approved '{key}' must be an existing absolute path.")
        return candidate.resolve()

    @staticmethod
    def _reveal_in_explorer(target: Path) -> None:
        windows_directory = Path(os.environ.get("WINDIR", r"C:\\Windows"))
        subprocess.run(
            (str(windows_directory / "explorer.exe"), f"/select,{target}"),
            check=True,
            shell=False,
        )

    @staticmethod
    def _launch_application(application: Path) -> None:
        subprocess.Popen((str(application),), shell=False)

    @staticmethod
    def _open_with_default_application(target: Path) -> None:
        os.startfile(str(target))

    @staticmethod
    def _result(
        approved_action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            approved_action.id,
            approved_action.action,
            approved_action.capability,
            approved_action.parameters,
            status,
            reason,
        )
