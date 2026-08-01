"""Native, recoverable macOS file disposition for one ApprovedAction."""

from __future__ import annotations

import platform
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSFileDispositionIntegration:
    """Translate only approved trash/restore actions to fixed Finder scripts."""

    TRASH = "macos.files.trash"
    RESTORE = "macos.files.restore_from_trash"

    _TRASH_SCRIPT = """on run argv
set sourcePath to item 1 of argv
tell application "Finder" to delete (POSIX file sourcePath)
end run"""

    _RESTORE_SCRIPT = """on run argv
set sourcePath to item 1 of argv
set destinationDirectory to item 2 of argv
tell application "Finder" to move (POSIX file sourcePath) to (POSIX file destinationDirectory)
end run"""

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        platform_name: str | None = None,
        trash_root: Path | None = None,
    ) -> None:
        self._runner = runner or self._run
        self._platform_name = platform_name or platform.system()
        self._trash_root = (trash_root or (Path.home() / ".Trash")).resolve()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(
                approved_action,
                ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS file disposition is available only on macOS.",
            )
        try:
            command = self._command_for(approved_action)
            self._runner(command)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def _command_for(self, approved_action: ApprovedAction) -> tuple[str, ...]:
        self._require_filesystem(approved_action)
        if approved_action.action == self.TRASH:
            target = self._existing_absolute_path(approved_action.parameters.get("target_path"))
            if self._is_within(target, self._trash_root):
                raise ValueError("An item already inside Trash cannot be trashed again.")
            return ("/usr/bin/osascript", "-e", self._TRASH_SCRIPT, "--", str(target))
        if approved_action.action == self.RESTORE:
            trash_path = self._existing_absolute_path(approved_action.parameters.get("trash_path"))
            if not self._is_within(trash_path, self._trash_root):
                raise ValueError("The approved restore source must be inside the current user's Trash.")
            restore_path = self._available_restore_path(approved_action.parameters.get("restore_path"))
            if restore_path.name != trash_path.name:
                raise ValueError("Restore cannot rename the trashed item.")
            return (
                "/usr/bin/osascript", "-e", self._RESTORE_SCRIPT, "--",
                str(trash_path), str(restore_path.parent),
            )
        raise ValueError("The approved action is not supported by macOS file disposition.")

    @staticmethod
    def _require_filesystem(approved_action: ApprovedAction) -> None:
        if approved_action.capability != "filesystem":
            raise ValueError("The approved action capability does not match file disposition.")

    @staticmethod
    def _existing_absolute_path(value: str | None) -> Path:
        if not value:
            raise ValueError("The approved action is missing an existing source path.")
        path = Path(value)
        if not path.is_absolute() or not path.exists():
            raise ValueError("The approved source must be an existing absolute path.")
        return path.resolve()

    @staticmethod
    def _available_restore_path(value: str | None) -> Path:
        if not value:
            raise ValueError("The approved action is missing a restore path.")
        path = Path(value)
        if not path.is_absolute() or path.exists() or not path.parent.exists():
            raise ValueError("The restore path must be absolute, absent, and have an existing parent.")
        return path

    @staticmethod
    def _is_within(path: Path, root: Path) -> bool:
        return path == root or root in path.parents

    @staticmethod
    def _run(command: tuple[str, ...]) -> None:
        subprocess.run(command, check=True, shell=False)

    @staticmethod
    def _result(
        action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id,
            action.action,
            action.capability,
            action.parameters,
            status,
            reason,
        )
