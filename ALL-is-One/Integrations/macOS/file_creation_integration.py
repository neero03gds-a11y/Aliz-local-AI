"""Atomic, no-overwrite macOS file and folder creation Integration."""

from __future__ import annotations

import os
import platform
from collections.abc import Callable
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSFileCreationIntegration:
    """Create only an approved empty file or folder inside the user's home."""

    CREATE_FILE = "macos.files.create_file"
    CREATE_TEXT_FILE = "macos.files.create_text_file"
    CREATE_FOLDER = "macos.files.create_folder"

    def __init__(
        self,
        *,
        creator: Callable[[str, Path], None] | None = None,
        text_creator: Callable[[Path, str], None] | None = None,
        platform_name: str | None = None,
        home_root: Path | None = None,
    ) -> None:
        self._creator = creator or self._create
        self._text_creator = text_creator or self._create_text
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()

    def execute(
        self,
        approved_action: ApprovedAction,
        *,
        text: str | None = None,
    ) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(
                approved_action,
                ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS file creation is available only on macOS.",
            )
        try:
            target = self._target_for(approved_action)
            if approved_action.action == self.CREATE_TEXT_FILE:
                if text is None:
                    raise ValueError("Text-file creation requires its one-use local payload.")
                encoded = text.encode("utf-8")
                if sha256(encoded).hexdigest() != approved_action.parameters.get("payload_sha256"):
                    raise ValueError("The text payload digest does not match the approved action.")
                if str(len(encoded)) != approved_action.parameters.get("payload_bytes"):
                    raise ValueError("The text payload size does not match the approved action.")
                self._text_creator(target, text)
            else:
                self._creator(approved_action.action, target)
        except ValueError as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def _target_for(self, action: ApprovedAction) -> Path:
        if action.action not in (self.CREATE_FILE, self.CREATE_TEXT_FILE, self.CREATE_FOLDER):
            raise ValueError("The approved action is not supported by macOS file creation.")
        if action.capability != "filesystem":
            raise ValueError("The approved action capability does not match file creation.")
        value = action.parameters.get("target_path")
        if not value:
            raise ValueError("The approved action is missing 'target_path'.")
        requested = Path(value)
        if not requested.is_absolute() or requested.exists():
            raise ValueError("The creation target must be an absent absolute path.")
        parent = requested.parent.resolve()
        if not parent.is_dir():
            raise ValueError("The creation target needs an existing parent folder.")
        if parent != self._home_root and self._home_root not in parent.parents:
            raise ValueError("File creation is restricted to the current user's home tree.")
        if requested.name in ("", ".", ".."):
            raise ValueError("The creation target needs a valid final name.")
        return parent / requested.name

    @staticmethod
    def _create(action: str, target: Path) -> None:
        if action == MacOSFileCreationIntegration.CREATE_FOLDER:
            target.mkdir(mode=0o700, exist_ok=False)
            return
        descriptor = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(descriptor)

    @staticmethod
    def _create_text(target: Path, text: str) -> None:
        descriptor = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8", closefd=True) as stream:
                stream.write(text)
                stream.flush()
                os.fsync(stream.fileno())
        except Exception:
            try:
                target.unlink(missing_ok=True)
            except OSError:
                pass
            raise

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
