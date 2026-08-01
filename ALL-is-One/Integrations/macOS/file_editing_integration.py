"""Recoverable, atomic macOS text-file replacement Integration."""

from __future__ import annotations

import os
import platform
import shutil
from hashlib import sha256
from pathlib import Path
from uuid import uuid4

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class MacOSFileEditingIntegration:
    """Replace one unchanged regular file after retaining an exact recovery copy."""

    REPLACE_TEXT = "macos.files.replace_text"
    DEFAULT_MAX_ORIGINAL_BYTES = 16 * 1_048_576

    def __init__(
        self,
        *,
        platform_name: str | None = None,
        home_root: Path | None = None,
        recovery_root: Path | None = None,
        max_original_bytes: int = DEFAULT_MAX_ORIGINAL_BYTES,
    ) -> None:
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()
        self._recovery_root = (
            recovery_root or self._home_root / ".all-is-one" / "recovery" / "file-edits"
        ).resolve()
        self._max_original_bytes = max_original_bytes
        if max_original_bytes <= 0:
            raise ValueError("The editable-file size limit must be positive.")

    def execute(self, action: ApprovedAction, *, text: str | None) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE,
                                "macOS file editing is available only on macOS.")
        try:
            if text is None:
                raise ValueError("Text replacement requires its one-use local payload.")
            target, recovery = self._paths_for(action)
            self._verify_payload(action, text)
            self._verify_original(action, target)
            self._replace_with_recovery(target, recovery, text)
        except ValueError as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(action, ActionExecutionStatus.FAILED, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _paths_for(self, action: ApprovedAction) -> tuple[Path, Path]:
        if action.action != self.REPLACE_TEXT or action.capability != "filesystem":
            raise ValueError("The approved action does not match macOS file editing.")
        target_value = action.parameters.get("target_path")
        recovery_value = action.parameters.get("recovery_path")
        if not target_value or not recovery_value:
            raise ValueError("File editing requires exact target and recovery paths.")
        target = Path(target_value)
        recovery = Path(recovery_value)
        if not target.is_absolute() or target.is_symlink() or not target.is_file():
            raise ValueError("The edit target must be an existing, non-symlink regular file.")
        if not recovery.is_absolute() or recovery.exists():
            raise ValueError("The recovery target must be an absent absolute path.")
        resolved_target = target.resolve()
        resolved_recovery = recovery.parent.resolve() / recovery.name
        self._require_home_member(resolved_target)
        if self._recovery_root not in resolved_recovery.parents:
            raise ValueError("The recovery copy must stay inside the configured recovery area.")
        return resolved_target, resolved_recovery

    def _verify_original(self, action: ApprovedAction, target: Path) -> None:
        content = target.read_bytes()
        if len(content) > self._max_original_bytes:
            raise ValueError("The existing file exceeds the recoverable edit size limit.")
        if sha256(content).hexdigest() != action.parameters.get("original_sha256"):
            raise ValueError("The file changed after review; a new proposal is required.")
        if str(len(content)) != action.parameters.get("original_bytes"):
            raise ValueError("The reviewed file size no longer matches the current file.")

    @staticmethod
    def _verify_payload(action: ApprovedAction, text: str) -> None:
        encoded = text.encode("utf-8")
        if sha256(encoded).hexdigest() != action.parameters.get("payload_sha256"):
            raise ValueError("The replacement payload digest does not match the approved action.")
        if str(len(encoded)) != action.parameters.get("payload_bytes"):
            raise ValueError("The replacement payload size does not match the approved action.")

    def _replace_with_recovery(self, target: Path, recovery: Path, text: str) -> None:
        recovery.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        descriptor = os.open(recovery, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.close(descriptor)
        temporary = target.parent / f".{target.name}.all-is-one-{uuid4().hex}.tmp"
        try:
            shutil.copyfile(target, recovery)
            os.chmod(recovery, 0o600)
            temporary_descriptor = os.open(
                temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, target.stat().st_mode & 0o777
            )
            try:
                with os.fdopen(temporary_descriptor, "w", encoding="utf-8", closefd=True) as stream:
                    stream.write(text)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temporary, target)
            except Exception:
                temporary.unlink(missing_ok=True)
                raise
        except Exception:
            recovery.unlink(missing_ok=True)
            raise

    def _require_home_member(self, path: Path) -> None:
        if path != self._home_root and self._home_root not in path.parents:
            raise ValueError("File editing is restricted to the current user's home tree.")

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus,
                reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id, action.action, action.capability, action.parameters, status, reason
        )
