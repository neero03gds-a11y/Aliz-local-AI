"""No-overwrite macOS move and rename Integration."""

from __future__ import annotations

import platform
import subprocess
from collections.abc import Callable
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSFileMovementIntegration:
    """Move one exact approved item inside the current user's home tree."""

    MOVE = "macos.files.move"

    def __init__(
        self,
        *,
        mover: Callable[[Path, Path], None] | None = None,
        platform_name: str | None = None,
        home_root: Path | None = None,
    ) -> None:
        self._mover = mover or self._move_without_overwrite
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()

    def execute(self, action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(
                action,
                ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS file movement is available only on macOS.",
            )
        try:
            source, target = self._paths_for(action)
            self._mover(source, target)
        except ValueError as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(action, ActionExecutionStatus.FAILED, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _paths_for(self, action: ApprovedAction) -> tuple[Path, Path]:
        if action.action != self.MOVE:
            raise ValueError("The approved action is not supported by macOS file movement.")
        if action.capability != "filesystem":
            raise ValueError("The approved action capability does not match file movement.")
        source_value = action.parameters.get("source_path")
        target_value = action.parameters.get("target_path")
        if not source_value or not target_value:
            raise ValueError("File movement requires exact source and target paths.")
        source = Path(source_value)
        target = Path(target_value)
        if not source.is_absolute() or not source.exists():
            raise ValueError("The move source must be an existing absolute path.")
        if not target.is_absolute() or target.exists() or not target.parent.exists():
            raise ValueError("The move target must be absent and have an existing parent.")
        resolved_source = source.resolve()
        resolved_parent = target.parent.resolve()
        resolved_target = resolved_parent / target.name
        self._require_home_member(resolved_source)
        self._require_home_member(resolved_target)
        if resolved_source == self._home_root:
            raise ValueError("The user's home root cannot be moved.")
        if resolved_source.is_dir() and resolved_source in resolved_target.parents:
            raise ValueError("A folder cannot be moved inside itself.")
        return resolved_source, resolved_target

    def _require_home_member(self, path: Path) -> None:
        if path != self._home_root and self._home_root not in path.parents:
            raise ValueError("File movement is restricted to the current user's home tree.")

    @staticmethod
    def _move_without_overwrite(source: Path, target: Path) -> None:
        subprocess.run(("/bin/mv", "-n", str(source), str(target)), check=True, shell=False)
        if source.exists() or not target.exists():
            raise OSError("The no-overwrite move did not complete.")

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
