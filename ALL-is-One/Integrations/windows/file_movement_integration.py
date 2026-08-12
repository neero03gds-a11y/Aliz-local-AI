"""Verified, no-overwrite Windows file and folder movement Integration."""

from __future__ import annotations

import os
import platform
import unicodedata
from collections.abc import Callable
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class WindowsFileMovementIntegration:
    MOVE = "windows.files.move"
    REPARSE_POINT_ATTRIBUTE = 0x400
    DEFAULT_MAX_FILE_BYTES = 256 * 1_048_576

    def __init__(
        self, *, mover: Callable[[Path, Path], None] | None = None,
        platform_name: str | None = None, home_root: Path | None = None,
        max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
    ) -> None:
        self._mover = mover or self._move_without_overwrite
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()
        self._max_file_bytes = max_file_bytes
        if max_file_bytes <= 0:
            raise ValueError("The movable-file size limit must be positive.")

    def execute(self, action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Windows":
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE,
                                "Windows file movement is available only on Windows.")
        try:
            source, target = self._paths_for(action)
            if source.is_file():
                if source.stat().st_size > self._max_file_bytes:
                    raise ValueError("The source exceeds the configured file-move size limit.")
                self._verify_file(action, source.read_bytes())
            elif "source_sha256" in action.parameters or "source_bytes" in action.parameters:
                raise ValueError("Folder movement cannot carry file-content evidence.")
            self._mover(source, target)
        except ValueError as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(action, ActionExecutionStatus.FAILED, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _paths_for(self, action: ApprovedAction) -> tuple[Path, Path]:
        if action.action != self.MOVE or action.capability != "filesystem":
            raise ValueError("The approved action does not match Windows file movement.")
        source_value = action.parameters.get("source_path")
        target_value = action.parameters.get("target_path")
        if not source_value or not target_value:
            raise ValueError("File movement requires exact source and target paths.")
        source, target = Path(source_value), Path(target_value)
        if not source.is_absolute() or not (source.is_file() or source.is_dir()):
            raise ValueError("The move source must be an existing file or folder.")
        if not target.is_absolute() or target.exists() or not target.parent.is_dir():
            raise ValueError("The move target must be absent and have an existing parent folder.")
        resolved_source = source.resolve()
        resolved_target = target.parent.resolve() / target.name
        self._require_home_member(resolved_source)
        self._require_home_member(resolved_target)
        self._reject_reparse_chain(resolved_source)
        self._reject_reparse_chain(resolved_target.parent)
        self._reject_name_collision(target)
        if resolved_source == self._home_root:
            raise ValueError("The user's home root cannot be moved.")
        if resolved_source.is_dir() and resolved_source in resolved_target.parents:
            raise ValueError("A folder cannot be moved inside itself.")
        return resolved_source, resolved_target

    @staticmethod
    def _reject_name_collision(target: Path) -> None:
        requested = target.name
        requested_key = unicodedata.normalize("NFC", requested).casefold()
        for existing in target.parent.iterdir():
            if unicodedata.normalize("NFC", existing.name).casefold() == requested_key:
                raise ValueError(
                    "The move target collides with an existing Windows or Unicode name."
                )

    def _verify_file(self, action: ApprovedAction, content: bytes) -> None:
        if len(content) > self._max_file_bytes:
            raise ValueError("The source exceeds the configured file-move size limit.")
        if sha256(content).hexdigest() != action.parameters.get("source_sha256"):
            raise ValueError("The source changed after review; a new proposal is required.")
        if str(len(content)) != action.parameters.get("source_bytes"):
            raise ValueError("The reviewed source size no longer matches the file.")

    def _reject_reparse_chain(self, path: Path) -> None:
        current = path
        while True:
            try:
                attributes = current.lstat().st_file_attributes
            except AttributeError:
                attributes = self.REPARSE_POINT_ATTRIBUTE if current.is_symlink() else 0
            if attributes & self.REPARSE_POINT_ATTRIBUTE:
                raise ValueError("File movement cannot traverse a reparse point.")
            if current == self._home_root:
                return
            if current.parent == current:
                raise ValueError("File movement is restricted to the configured home tree.")
            current = current.parent

    @staticmethod
    def _move_without_overwrite(source: Path, target: Path) -> None:
        if target.exists():
            raise FileExistsError("The move target already exists.")
        os.rename(source, target)
        if source.exists() or not target.exists():
            raise OSError("The no-overwrite move did not complete.")

    def _require_home_member(self, path: Path) -> None:
        if path != self._home_root and self._home_root not in path.parents:
            raise ValueError("File movement is restricted to the configured home tree.")

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus,
                reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id, action.action, action.capability, action.parameters, status, reason
        )
