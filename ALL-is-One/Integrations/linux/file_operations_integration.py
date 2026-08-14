"""No-clobber, home-bounded Linux file operations with recovery evidence."""

from __future__ import annotations

import json
import os
import platform
import shutil
import stat
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class LinuxFileOperationsIntegration:
    PREFIX = "linux.files."
    MAX_ITEMS = 1024
    MAX_BYTES = 256 * 1_048_576

    def __init__(self, *, platform_name: str | None = None, home_root: Path | None = None, recovery_root: Path | None = None, evidence_root: Path | None = None) -> None:
        self._platform = platform_name or platform.system()
        self._home = (home_root or Path.home()).resolve()
        self._recovery = (recovery_root or self._home / ".all-is-one" / "recovery" / "file-edits").resolve()
        self._evidence = (evidence_root or self._home / ".all-is-one" / "disposals").resolve()
        self._trash_files = (self._home / ".local" / "share" / "Trash" / "files").resolve()
        self._trash_info = (self._home / ".local" / "share" / "Trash" / "info").resolve()

    def execute(self, action: ApprovedAction, *, text: str | None = None) -> ActionExecutionResult:
        if self._platform != "Linux" or action.capability != "filesystem" or not action.action.startswith(self.PREFIX):
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, "linux_filesystem_operation_required")
        try:
            name = action.action.removeprefix(self.PREFIX)
            if name in {"create_file", "create_text_file", "create_folder"}: self._create(action, text)
            elif name == "copy": self._copy(action)
            elif name == "move": self._move(action)
            elif name == "replace_text": self._replace(action, text)
            elif name == "trash": self._trash(action)
            elif name == "restore_from_trash": self._restore(action)
            else: raise ValueError("unsupported_linux_file_operation")
        except (ValueError, UnicodeError) as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(action, ActionExecutionStatus.FAILED, error.__class__.__name__)
        return self._result(action, ActionExecutionStatus.SUCCESS)

    @classmethod
    def manifest(cls, source: Path) -> tuple[str, int, int]:
        entries: list[str] = []
        total = 0
        paths = [source] if source.is_file() else [source, *sorted(source.rglob("*"))]
        for path in paths:
            mode = path.lstat().st_mode
            if stat.S_ISLNK(mode) or not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)):
                raise ValueError("File trees cannot contain links or special files.")
            relative = "." if path == source else path.relative_to(source).as_posix()
            if stat.S_ISREG(mode):
                content = path.read_bytes(); total += len(content)
                entries.append(f"f\0{relative}\0{len(content)}\0{sha256(content).hexdigest()}")
            else: entries.append(f"d\0{relative}")
            if len(entries) > cls.MAX_ITEMS or total > cls.MAX_BYTES:
                raise ValueError("The source exceeds the bounded copy/move limits.")
        digest = sha256("\n".join(entries).encode()).hexdigest()
        return digest, len(entries), total

    def _paths(self, action: ApprovedAction) -> tuple[Path, Path]:
        source = self._existing(action.parameters.get("source_path", ""))
        target = self._absent(action.parameters.get("target_path", ""))
        expected = (action.parameters.get("source_manifest_sha256"), action.parameters.get("source_item_count"), action.parameters.get("source_bytes"))
        actual = self.manifest(source)
        if expected != (actual[0], str(actual[1]), str(actual[2])):
            raise ValueError("source_changed_after_review")
        return source, target

    def _create(self, action: ApprovedAction, text: str | None) -> None:
        target = self._absent(action.parameters.get("target_path", ""))
        if action.action.endswith("create_folder"):
            target.mkdir(mode=0o700)
            return
        payload = b"" if action.action.endswith("create_file") else self._payload(action, text)
        descriptor = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        try:
            with os.fdopen(descriptor, "wb") as stream: stream.write(payload); stream.flush(); os.fsync(stream.fileno())
        except Exception:
            target.unlink(missing_ok=True); raise

    def _copy(self, action: ApprovedAction) -> None:
        source, target = self._paths(action)
        if source.is_file():
            self._write_exclusive(target, source.read_bytes())
        else:
            target.mkdir(mode=0o700)
            try:
                for item in sorted(source.rglob("*")):
                    relative = item.relative_to(source); destination = target / relative
                    if item.is_dir(): destination.mkdir(mode=0o700)
                    else: self._write_exclusive(destination, item.read_bytes())
            except Exception:
                shutil.rmtree(target); raise
        if not self._matches_review(action, target):
            if target.is_dir(): shutil.rmtree(target)
            else: target.unlink(missing_ok=True)
            raise ValueError("source_changed_during_copy")

    def _move(self, action: ApprovedAction) -> None:
        source, target = self._paths(action)
        if source.stat().st_dev != target.parent.stat().st_dev:
            raise ValueError("cross_mount_move_unsupported")
        if source.is_dir() and source in target.parents:
            raise ValueError("folder_cannot_move_inside_itself")
        os.rename(source, target)
        if not self._matches_review(action, target):
            os.rename(target, source)
            raise ValueError("source_changed_during_move")

    def _replace(self, action: ApprovedAction, text: str | None) -> None:
        target = self._regular(action.parameters.get("target_path", "")); original = target.read_bytes(); original.decode("utf-8")
        if sha256(original).hexdigest() != action.parameters.get("original_sha256") or str(len(original)) != action.parameters.get("original_bytes"):
            raise ValueError("source_changed_after_review")
        recovery = Path(action.parameters.get("recovery_path", ""))
        if not recovery.is_absolute() or recovery.exists() or recovery.parent.resolve() != self._recovery:
            raise ValueError("invalid_recovery_target")
        replacement = self._payload(action, text)
        self._recovery.mkdir(mode=0o700, parents=True, exist_ok=True)
        self._write_exclusive(recovery, original)
        temporary = target.parent / f".{target.name}.all-is-one-{action.id}.tmp"
        try:
            self._write_exclusive(temporary, replacement)
            if target.read_bytes() != original:
                temporary.unlink(missing_ok=True); recovery.unlink(missing_ok=True)
                raise ValueError("source_changed_during_edit")
            os.replace(temporary, target)
        except Exception:
            temporary.unlink(missing_ok=True); raise

    def _trash(self, action: ApprovedAction) -> None:
        source = self._existing(action.parameters.get("target_path", "")); trash = Path(action.parameters.get("trash_path", "")); evidence_id = action.parameters.get("evidence_id", "")
        if not evidence_id.isalnum() or trash.parent.resolve() != self._trash_files or trash.exists():
            raise ValueError("invalid_trash_contract")
        self._trash_files.mkdir(mode=0o700, parents=True, exist_ok=True); self._trash_info.mkdir(mode=0o700, parents=True, exist_ok=True); self._evidence.mkdir(mode=0o700, parents=True, exist_ok=True)
        if source.stat().st_dev != self._trash_files.stat().st_dev:
            raise ValueError("cross_mount_trash_unsupported")
        evidence = self._evidence / f"{evidence_id}.json"; info = self._trash_info / f"{trash.name}.trashinfo"
        if evidence.exists() or info.exists(): raise ValueError("disposal_evidence_collision")
        os.rename(source, trash)
        try:
            self._write_exclusive(info, f"[Trash Info]\nPath={quote(str(source))}\n".encode())
            self._write_exclusive(evidence, json.dumps({"original_path": str(source), "trash_path": str(trash)}, sort_keys=True).encode())
        except Exception:
            os.rename(trash, source); info.unlink(missing_ok=True); evidence.unlink(missing_ok=True); raise

    def _matches_review(self, action: ApprovedAction, path: Path) -> bool:
        actual = self.manifest(path)
        return (action.parameters.get("source_manifest_sha256"), action.parameters.get("source_item_count"), action.parameters.get("source_bytes")) == (actual[0], str(actual[1]), str(actual[2]))

    def _restore(self, action: ApprovedAction) -> None:
        evidence_id = action.parameters.get("evidence_id", ""); evidence = self._evidence / f"{evidence_id}.json"
        if not evidence_id.isalnum() or not evidence.is_file() or evidence.is_symlink(): raise ValueError("missing_all_is_one_disposal_evidence")
        data = json.loads(evidence.read_text(encoding="utf-8")); trash = self._existing(str(data.get("trash_path", ""))); restore = self._absent(str(data.get("original_path", "")))
        if str(trash) != action.parameters.get("trash_path") or str(restore) != action.parameters.get("restore_path") or trash.parent != self._trash_files:
            raise ValueError("restore_evidence_mismatch")
        os.rename(trash, restore)
        (self._trash_info / f"{trash.name}.trashinfo").unlink(missing_ok=True); evidence.unlink()

    def _payload(self, action: ApprovedAction, text: str | None) -> bytes:
        if text is None: raise ValueError("missing_one_use_text_payload")
        encoded = text.encode("utf-8")
        if sha256(encoded).hexdigest() != action.parameters.get("payload_sha256") or str(len(encoded)) != action.parameters.get("payload_bytes"):
            raise ValueError("payload_evidence_mismatch")
        return encoded

    def _member(self, path: Path) -> Path:
        resolved = path.resolve()
        if resolved != self._home and self._home not in resolved.parents: raise ValueError("path_outside_configured_home")
        return resolved

    def _existing(self, value: str) -> Path:
        path = Path(value)
        if not value or not path.is_absolute() or path.is_symlink() or not (path.is_file() or path.is_dir()): raise ValueError("invalid_existing_path")
        resolved = self._member(path)
        if resolved == self._home: raise ValueError("home_root_cannot_be_source")
        return resolved

    def _regular(self, value: str) -> Path:
        path = self._existing(value)
        if not path.is_file(): raise ValueError("regular_file_required")
        return path

    def _absent(self, value: str) -> Path:
        path = Path(value)
        if not value or not path.is_absolute() or path.exists() or not path.parent.is_dir() or path.parent.is_symlink() or path.name in {"", ".", ".."}: raise ValueError("invalid_absent_target")
        return self._member(path.parent) / path.name

    @staticmethod
    def _write_exclusive(path: Path, content: bytes) -> None:
        descriptor = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        try:
            with os.fdopen(descriptor, "wb") as stream: stream.write(content); stream.flush(); os.fsync(stream.fileno())
        except Exception:
            path.unlink(missing_ok=True); raise

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
