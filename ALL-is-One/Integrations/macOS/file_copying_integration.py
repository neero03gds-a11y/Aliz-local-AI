"""Verified, no-overwrite macOS regular-file copying Integration."""

from __future__ import annotations

import os
import platform
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSFileCopyingIntegration:
    """Copy one reviewed regular file to one absent target inside the home tree."""

    COPY_FILE = "macos.files.copy_file"
    DEFAULT_MAX_BYTES = 256 * 1_048_576

    def __init__(
        self,
        *,
        platform_name: str | None = None,
        home_root: Path | None = None,
        max_bytes: int = DEFAULT_MAX_BYTES,
    ) -> None:
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()
        self._max_bytes = max_bytes
        if max_bytes <= 0:
            raise ValueError("The file-copy size limit must be positive.")

    def execute(self, action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE,
                                "macOS file copying is available only on macOS.")
        try:
            source, target = self._paths_for(action)
            content = source.read_bytes()
            self._verify_source(action, content)
            self._copy_exclusive(target, content, source.stat().st_mode & 0o777)
        except ValueError as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(action, ActionExecutionStatus.FAILED, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _paths_for(self, action: ApprovedAction) -> tuple[Path, Path]:
        if action.action != self.COPY_FILE or action.capability != "filesystem":
            raise ValueError("The approved action does not match macOS file copying.")
        source_value = action.parameters.get("source_path")
        target_value = action.parameters.get("target_path")
        if not source_value or not target_value:
            raise ValueError("File copying requires exact source and target paths.")
        source = Path(source_value)
        target = Path(target_value)
        if not source.is_absolute() or source.is_symlink() or not source.is_file():
            raise ValueError("The copy source must be an existing, non-symlink regular file.")
        if not target.is_absolute() or target.exists() or not target.parent.exists():
            raise ValueError("The copy target must be absent and have an existing parent.")
        resolved_source = source.resolve()
        resolved_target = target.parent.resolve() / target.name
        self._require_home_member(resolved_source)
        self._require_home_member(resolved_target)
        return resolved_source, resolved_target

    def _verify_source(self, action: ApprovedAction, content: bytes) -> None:
        if len(content) > self._max_bytes:
            raise ValueError("The source exceeds the configured file-copy size limit.")
        if sha256(content).hexdigest() != action.parameters.get("source_sha256"):
            raise ValueError("The source changed after review; a new proposal is required.")
        if str(len(content)) != action.parameters.get("source_bytes"):
            raise ValueError("The reviewed source size no longer matches the file.")

    @staticmethod
    def _copy_exclusive(target: Path, content: bytes, mode: int) -> None:
        descriptor = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, mode or 0o600)
        try:
            with os.fdopen(descriptor, "wb", closefd=True) as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
        except Exception:
            target.unlink(missing_ok=True)
            raise

    def _require_home_member(self, path: Path) -> None:
        if path != self._home_root and self._home_root not in path.parents:
            raise ValueError("File copying is restricted to the current user's home tree.")

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus,
                reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id, action.action, action.capability, action.parameters, status, reason
        )
