"""Narrow Linux desktop Integration for already consumed Core actions."""

from __future__ import annotations

import platform
import os
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class LinuxUseIntegration:
    """Execute three fixed, visible desktop operations without a shell."""

    APPLICATION_OPEN = "linux.application.open"
    FOLDER_REVEAL = "linux.file_manager.reveal"
    DOCUMENT_OPEN = "linux.document.open"
    _EXECUTABLE_SUFFIXES = frozenset({
        ".appimage", ".bin", ".desktop", ".run", ".sh", ".so",
    })

    def __init__(
        self,
        *,
        application_launcher: Callable[[Path], None] | None = None,
        folder_revealer: Callable[[Path], None] | None = None,
        document_opener: Callable[[Path], None] | None = None,
        platform_name: str | None = None,
        gio_path: str | None = None,
    ) -> None:
        self._gio_path = gio_path or shutil.which("gio")
        self._application_launcher = application_launcher or self._launch_application
        self._folder_revealer = folder_revealer or self._open_with_default_handler
        self._document_opener = document_opener or self._open_with_default_handler
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Linux":
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "Linux Use Integration is available only on Linux.")
        try:
            operation, target = self._operation_for(approved_action)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        try:
            if operation == self.APPLICATION_OPEN:
                self._application_launcher(target)
            elif operation == self.FOLDER_REVEAL:
                self._folder_revealer(target)
            else:
                self._document_opener(target)
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    @classmethod
    def _operation_for(cls, approved_action: ApprovedAction) -> tuple[str, Path]:
        if approved_action.action == cls.APPLICATION_OPEN:
            cls._require_capability(approved_action, "applications")
            application = cls._existing_absolute_path(approved_action, "application_path")
            if not application.is_file() or not os.access(application, os.X_OK):
                raise ValueError("The approved application must be an existing executable file.")
            return approved_action.action, application
        cls._require_capability(approved_action, "filesystem")
        target = cls._existing_absolute_path(approved_action, "target_path")
        if approved_action.action == cls.FOLDER_REVEAL:
            if not target.is_dir():
                raise ValueError("The approved reveal target must be an existing folder.")
            return approved_action.action, target
        if approved_action.action == cls.DOCUMENT_OPEN:
            if not target.is_file() or not cls.is_document_target(target):
                raise ValueError("The approved target must be an existing non-executable document file.")
            return approved_action.action, target
        raise ValueError("The approved action is not supported by Linux Use Integration.")

    @classmethod
    def is_document_target(cls, target: Path) -> bool:
        return target.suffix.lower() not in cls._EXECUTABLE_SUFFIXES and not target.stat().st_mode & 0o111

    @staticmethod
    def _require_capability(approved_action: ApprovedAction, expected: str) -> None:
        if approved_action.capability != expected:
            raise ValueError("The approved action capability does not match this Linux operation.")

    @staticmethod
    def _existing_absolute_path(approved_action: ApprovedAction, key: str) -> Path:
        value = approved_action.parameters.get(key)
        if not value:
            raise ValueError(f"The approved action is missing '{key}'.")
        candidate = Path(value)
        if not candidate.is_absolute() or not candidate.exists():
            raise ValueError(f"The approved '{key}' must be an existing absolute path.")
        return candidate.resolve()

    @staticmethod
    def _launch_application(application: Path) -> None:
        subprocess.Popen(
            (str(application),), shell=False, stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
        )

    def _open_with_default_handler(self, target: Path) -> None:
        self._run_gio("open", target)

    def _run_gio(self, verb: str, target: Path) -> None:
        if self._gio_path is None:
            raise OSError("The fixed gio desktop launcher is unavailable.")
        subprocess.Popen(
            (self._gio_path, verb, str(target)),
            shell=False,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )

    @staticmethod
    def _result(approved_action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(
            approved_action.id, approved_action.action, approved_action.capability,
            approved_action.parameters, status, reason,
        )
