"""Verified, no-overwrite macOS regular-file copying Integration."""

from __future__ import annotations

import os
import platform
import json
import shutil
import stat
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


@dataclass(frozen=True, slots=True)
class FolderCopyEvidence:
    manifest_sha256: str
    item_count: int
    byte_count: int


class MacOSFileCopyingIntegration:
    """Copy one reviewed regular file to one absent target inside the home tree."""

    COPY_FILE = "macos.files.copy_file"
    COPY_FOLDER = "macos.files.copy_folder"
    DEFAULT_MAX_BYTES = 256 * 1_048_576
    DEFAULT_MAX_ITEMS = 10_000

    def __init__(
        self,
        *,
        platform_name: str | None = None,
        home_root: Path | None = None,
        max_bytes: int = DEFAULT_MAX_BYTES,
        max_items: int = DEFAULT_MAX_ITEMS,
    ) -> None:
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()
        self._max_bytes = max_bytes
        self._max_items = max_items
        if max_bytes <= 0 or max_items <= 0:
            raise ValueError("The copy size and item limits must be positive.")

    def execute(self, action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE,
                                "macOS file copying is available only on macOS.")
        try:
            source, target = self._paths_for(action)
            if action.action == self.COPY_FOLDER:
                evidence = self.inspect_folder(
                    source, max_bytes=self._max_bytes, max_items=self._max_items,
                )
                self._verify_folder_source(action, evidence)
                self._copy_folder_exclusive(
                    source, target, evidence, max_bytes=self._max_bytes,
                    max_items=self._max_items,
                )
            else:
                content = source.read_bytes()
                self._verify_source(action, content)
                self._copy_exclusive(target, content, source.stat().st_mode & 0o777)
        except ValueError as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(action, ActionExecutionStatus.FAILED, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _paths_for(self, action: ApprovedAction) -> tuple[Path, Path]:
        if action.action not in (self.COPY_FILE, self.COPY_FOLDER) or action.capability != "filesystem":
            raise ValueError("The approved action does not match macOS file copying.")
        source_value = action.parameters.get("source_path")
        target_value = action.parameters.get("target_path")
        if not source_value or not target_value:
            raise ValueError("File copying requires exact source and target paths.")
        source = Path(source_value)
        target = Path(target_value)
        if not source.is_absolute() or source.is_symlink():
            raise ValueError("The copy source must be an existing non-symlink item.")
        if action.action == self.COPY_FILE and not source.is_file():
            raise ValueError("The file-copy source must be a regular file.")
        if action.action == self.COPY_FOLDER and not source.is_dir():
            raise ValueError("The folder-copy source must be a directory.")
        if not target.is_absolute() or target.exists() or not target.parent.exists():
            raise ValueError("The copy target must be absent and have an existing parent.")
        resolved_source = source.resolve()
        resolved_target = target.parent.resolve() / target.name
        self._require_home_member(resolved_source)
        self._require_home_member(resolved_target)
        if action.action == self.COPY_FOLDER and (
            resolved_source == resolved_target or resolved_source in resolved_target.parents
        ):
            raise ValueError("A folder cannot be copied into its own source tree.")
        return resolved_source, resolved_target

    def _verify_source(self, action: ApprovedAction, content: bytes) -> None:
        if len(content) > self._max_bytes:
            raise ValueError("The source exceeds the configured file-copy size limit.")
        if sha256(content).hexdigest() != action.parameters.get("source_sha256"):
            raise ValueError("The source changed after review; a new proposal is required.")
        if str(len(content)) != action.parameters.get("source_bytes"):
            raise ValueError("The reviewed source size no longer matches the file.")

    @staticmethod
    def inspect_folder(
        source: Path,
        *,
        max_bytes: int = DEFAULT_MAX_BYTES,
        max_items: int = DEFAULT_MAX_ITEMS,
    ) -> FolderCopyEvidence:
        """Build a content-bound manifest without exposing its paths to Core."""
        if not source.is_absolute() or source.is_symlink() or not source.is_dir():
            raise ValueError("Folder evidence requires a non-symlink directory.")
        entries: list[dict[str, object]] = []
        total_bytes = 0
        for path in sorted(source.rglob("*"), key=lambda item: item.relative_to(source).as_posix()):
            relative = path.relative_to(source).as_posix()
            metadata = path.lstat()
            if stat.S_ISLNK(metadata.st_mode):
                raise ValueError("Folder copying does not follow symbolic links.")
            if stat.S_ISDIR(metadata.st_mode):
                entries.append({"path": relative, "kind": "directory"})
            elif stat.S_ISREG(metadata.st_mode):
                content = path.read_bytes()
                total_bytes += len(content)
                entries.append({
                    "path": relative,
                    "kind": "file",
                    "bytes": len(content),
                    "sha256": sha256(content).hexdigest(),
                })
            else:
                raise ValueError("Folder copying rejects sockets, devices and other special files.")
            if len(entries) > max_items or total_bytes > max_bytes:
                raise ValueError("The folder exceeds the configured copy limits.")
        encoded = json.dumps(entries, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return FolderCopyEvidence(sha256(encoded).hexdigest(), len(entries), total_bytes)

    @staticmethod
    def _verify_folder_source(action: ApprovedAction, evidence: FolderCopyEvidence) -> None:
        if evidence.manifest_sha256 != action.parameters.get("source_manifest_sha256"):
            raise ValueError("The source folder changed after review; a new proposal is required.")
        if str(evidence.item_count) != action.parameters.get("source_item_count"):
            raise ValueError("The reviewed folder item count no longer matches.")
        if str(evidence.byte_count) != action.parameters.get("source_bytes"):
            raise ValueError("The reviewed folder byte count no longer matches.")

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

    @classmethod
    def _copy_folder_exclusive(
        cls,
        source: Path,
        target: Path,
        expected: FolderCopyEvidence,
        *,
        max_bytes: int,
        max_items: int,
    ) -> None:
        target.mkdir(mode=source.stat().st_mode & 0o777 or 0o700, exist_ok=False)
        try:
            for path in sorted(source.rglob("*"), key=lambda item: item.relative_to(source).as_posix()):
                relative = path.relative_to(source)
                destination = target / relative
                metadata = path.lstat()
                if stat.S_ISLNK(metadata.st_mode):
                    raise ValueError("Folder copying does not follow symbolic links.")
                if stat.S_ISDIR(metadata.st_mode):
                    destination.mkdir(mode=metadata.st_mode & 0o777 or 0o700, exist_ok=False)
                elif stat.S_ISREG(metadata.st_mode):
                    cls._copy_exclusive(destination, path.read_bytes(), metadata.st_mode & 0o777)
                else:
                    raise ValueError("Folder copying rejects sockets, devices and other special files.")
            copied = cls.inspect_folder(target, max_bytes=max_bytes, max_items=max_items)
            current_source = cls.inspect_folder(source, max_bytes=max_bytes, max_items=max_items)
            if copied != expected or current_source != expected:
                raise ValueError("The folder changed during copying; the incomplete copy was removed.")
        except Exception:
            shutil.rmtree(target)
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
