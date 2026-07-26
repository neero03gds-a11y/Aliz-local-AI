"""Narrow macOS Shortcuts execution Integration for consumed Core actions.

The integration exposes one fixed native invocation only. It does not accept a
shell command, Shortcut source, flags, or arbitrary target. Before every
execution attempt it re-reads the local catalog and accepts only the exact
name previously approved by the Core.
"""

from __future__ import annotations

import platform
import subprocess
from collections.abc import Callable

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Platform.macOS.shortcuts_discovery import MacOSShortcutsDiscovery


class MacOSShortcutsIntegration:
    """Run one catalog-confirmed Shortcut after Core approval consumption."""

    SHORTCUT_RUN = "macos.shortcuts.run"

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        catalog_provider: Callable[[], tuple[str, ...]] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._runner = runner or self._run_shortcut
        self._catalog_provider = catalog_provider or self._list_shortcuts
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        """Execute only the exact Core-approved name that remains locally listed."""
        if self._platform_name != "Darwin":
            return self._result(
                approved_action,
                ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS Shortcuts execution is available only on macOS.",
            )
        try:
            command = self._command_for(approved_action)
        except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        try:
            self._runner(command)
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def _command_for(self, approved_action: ApprovedAction) -> tuple[str, ...]:
        if approved_action.action != self.SHORTCUT_RUN:
            raise ValueError("The approved action is not a supported macOS Shortcut operation.")
        if approved_action.capability != "developer_tools":
            raise ValueError("The approved action capability does not match macOS Shortcuts execution.")
        name = approved_action.parameters.get("shortcut_name")
        if not name:
            raise ValueError("The approved action is missing 'shortcut_name'.")
        if name not in self._catalog_provider():
            raise ValueError("The approved Shortcut is no longer present in the local catalog.")
        return ("/usr/bin/shortcuts", "run", name)

    @staticmethod
    def _list_shortcuts() -> tuple[str, ...]:
        return MacOSShortcutsDiscovery().list()

    @staticmethod
    def _run_shortcut(command: tuple[str, ...]) -> None:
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
