"""Narrow macOS visual-open Integration for already consumed Core actions."""

from __future__ import annotations

import platform
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSUseIntegration:
    """Execute only a fixed, visible macOS open operation for an ApprovedAction.

    This is intentionally not a terminal-command facility.  It accepts no
    caller-supplied executable or flags: each supported action is translated to
    one fixed ``/usr/bin/open`` invocation and its parameters are taken only
    from the consumed Core authorisation.
    """

    APPLICATION_OPEN = "macos.application.open"
    FINDER_REVEAL = "macos.finder.reveal"
    DOCUMENT_OPEN = "macos.document.open"

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._runner = runner or self._run_open
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        """Perform one whitelisted visual operation or return an explained failure."""
        if self._platform_name != "Darwin":
            return self._result(
                approved_action,
                ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS Use Integration is available only on macOS.",
            )
        try:
            command = self._command_for(approved_action)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        try:
            self._runner(command)
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    @classmethod
    def _command_for(cls, approved_action: ApprovedAction) -> tuple[str, ...]:
        parameters = approved_action.parameters
        if approved_action.action == cls.APPLICATION_OPEN:
            cls._require_capability(approved_action, "applications")
            application = cls._existing_absolute_path(parameters, "application_path", suffix=".app")
            return ("/usr/bin/open", str(application))
        if approved_action.action == cls.FINDER_REVEAL:
            cls._require_capability(approved_action, "filesystem")
            target = cls._existing_absolute_path(parameters, "target_path")
            return ("/usr/bin/open", "-R", str(target))
        if approved_action.action == cls.DOCUMENT_OPEN:
            target = cls._existing_absolute_path(parameters, "target_path")
            application_path = parameters.get("application_path")
            if application_path:
                cls._require_capability(approved_action, "applications")
                application = cls._existing_absolute_path(parameters, "application_path", suffix=".app")
                return ("/usr/bin/open", "-a", str(application), str(target))
            cls._require_capability(approved_action, "filesystem")
            return ("/usr/bin/open", str(target))
        raise ValueError("The approved action is not supported by macOS Use Integration.")

    @staticmethod
    def _require_capability(approved_action: ApprovedAction, expected: str) -> None:
        if approved_action.capability != expected:
            raise ValueError("The approved action capability does not match this macOS operation.")

    @staticmethod
    def _existing_absolute_path(
        parameters: dict[str, str] | object, key: str, *, suffix: str | None = None
    ) -> Path:
        value = getattr(parameters, "get")(key)
        if not value:
            raise ValueError(f"The approved action is missing '{key}'.")
        candidate = Path(value)
        if not candidate.is_absolute() or not candidate.exists():
            raise ValueError(f"The approved '{key}' must be an existing absolute path.")
        if suffix is not None and candidate.suffix.lower() != suffix:
            raise ValueError(f"The approved '{key}' must identify a {suffix} bundle.")
        return candidate.resolve()

    @staticmethod
    def _run_open(command: tuple[str, ...]) -> None:
        subprocess.run(command, check=True, shell=False)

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
