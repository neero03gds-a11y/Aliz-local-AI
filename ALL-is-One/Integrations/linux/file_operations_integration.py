"""Descriptor-bound, no-clobber Linux file operations with recovery evidence."""

from __future__ import annotations

import ctypes
from datetime import datetime
import errno
from hashlib import sha256
import json
import os
import platform
from pathlib import Path
import re
import stat
from collections.abc import Callable
from urllib.parse import quote

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


class LinuxFileOperationsIntegration:
    PREFIX = "linux.files."
    MAX_ITEMS = 1
    MAX_BYTES = 256 * 1_048_576
    MAX_EDIT_BYTES = 16 * 1_048_576
    MAX_EVIDENCE_BYTES = 65_536
    MAX_TRASHINFO_BYTES = 4_096
    RENAME_NOREPLACE = 1
    RENAME_EXCHANGE = 2
    _HEX_ID = re.compile(r"[0-9a-f]{32}\Z")

    def __init__(self, *, platform_name: str | None = None, home_root: Path | None = None, recovery_root: Path | None = None, evidence_root: Path | None = None, race_hook: Callable[[str, dict[str, object]], None] | None = None) -> None:
        self._platform = platform_name or platform.system()
        self._home = (home_root or Path.home()).absolute()
        self._recovery = (recovery_root or self._home / ".all-is-one" / "recovery" / "file-edits").absolute()
        self._evidence = (evidence_root or self._home / ".all-is-one" / "disposals").absolute()
        self._trash_files = (self._home / ".local" / "share" / "Trash" / "files").absolute()
        self._trash_info = (self._home / ".local" / "share" / "Trash" / "info").absolute()
        self._race_hook = race_hook or (lambda _point, _context: None)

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
            if error.errno == errno.EEXIST: reason = "target_exists"
            elif error.errno == errno.EIO and error.strerror == "edit_recovery_failure": reason = "edit_recovery_failure"
            else: reason = error.__class__.__name__
            status = ActionExecutionStatus.NOT_EXECUTABLE if error.errno in {errno.EEXIST, errno.ENOENT, errno.ELOOP, errno.ENOTDIR} else ActionExecutionStatus.FAILED
            return self._result(action, status, reason)
        return self._result(action, ActionExecutionStatus.SUCCESS)

    @classmethod
    def manifest(cls, source: Path) -> tuple[str, int, int]:
        source = source.absolute()
        parent = os.open(source.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            descriptor = os.open(source.name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=parent)
            try: return cls._manifest_fd(descriptor)
            finally: os.close(descriptor)
        finally: os.close(parent)

    @classmethod
    def _manifest_fd(cls, descriptor: int) -> tuple[str, int, int]:
        info = os.fstat(descriptor)
        if not stat.S_ISREG(info.st_mode): raise ValueError("bounded_regular_file_required")
        os.lseek(descriptor, 0, os.SEEK_SET); digest = sha256(); total = 0
        while True:
            chunk = os.read(descriptor, 1_048_576)
            if not chunk: break
            digest.update(chunk); total += len(chunk)
            if total > cls.MAX_BYTES: raise ValueError("source_exceeds_bounded_limits")
        manifest = sha256(f"f\0.\0{total}\0{digest.hexdigest()}".encode()).hexdigest()
        return manifest, 1, total

    def _open_parent(self, path: Path) -> tuple[int, str]:
        path = path.absolute()
        try: relative = path.relative_to(self._home)
        except ValueError as error: raise ValueError("path_outside_configured_home") from error
        if not relative.parts or any(part in {"", ".", ".."} for part in relative.parts): raise ValueError("invalid_exact_path")
        current = os.open(self._home, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for component in relative.parts[:-1]:
                following = os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=current)
                os.close(current); current = following
            return current, relative.parts[-1]
        except Exception:
            os.close(current); raise

    @staticmethod
    def _open_file(parent: int, leaf: str) -> int:
        descriptor = os.open(leaf, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=parent)
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            os.close(descriptor); raise ValueError("bounded_regular_file_required")
        return descriptor

    @staticmethod
    def _open_file_rw(parent: int, leaf: str) -> int:
        descriptor = os.open(leaf, os.O_RDWR | os.O_NOFOLLOW, dir_fd=parent)
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            os.close(descriptor); raise ValueError("bounded_regular_file_required")
        return descriptor

    @classmethod
    def _matches(cls, action: ApprovedAction, descriptor: int) -> bool:
        actual = cls._manifest_fd(descriptor)
        expected = (action.parameters.get("source_manifest_sha256"), action.parameters.get("source_item_count"), action.parameters.get("source_bytes"))
        return expected == (actual[0], str(actual[1]), str(actual[2]))

    def _create(self, action: ApprovedAction, text: str | None) -> None:
        parent, leaf = self._open_parent(Path(action.parameters.get("target_path", "")))
        try:
            if action.action.endswith("create_folder"): os.mkdir(leaf, 0o700, dir_fd=parent); return
            payload = b"" if action.action.endswith("create_file") else self._payload(action, text)
            self._write_exclusive(parent, leaf, payload)
        finally: os.close(parent)

    def _copy(self, action: ApprovedAction) -> None:
        source_parent, source_leaf = self._open_parent(Path(action.parameters.get("source_path", "")))
        target_parent, target_leaf = self._open_parent(Path(action.parameters.get("target_path", "")))
        source = None
        try:
            source = self._open_file(source_parent, source_leaf)
            identity = self._identity(source)
            if not self._matches(action, source): raise ValueError("source_changed_after_review")
            content = self._read_fd(source, self.MAX_BYTES)
            if self._identity(source) != identity or not self._matches(action, source): raise ValueError("source_changed_during_copy")
            created = self._write_exclusive_open(target_parent, target_leaf, content)
            try:
                created_identity = self._identity(created)
                if not self._matches(action, created):
                    raise ValueError("copy_verification_failed")
                self._race_hook("copy_after_write", {"target_parent": target_parent, "target_leaf": target_leaf})
                current = self._open_file(target_parent, target_leaf)
                try:
                    if self._identity(current) != created_identity or not self._matches(action, current):
                        raise ValueError("copy_target_identity_mismatch")
                finally: os.close(current)
            finally: os.close(created)
        finally:
            if source is not None: os.close(source)
            os.close(source_parent); os.close(target_parent)

    def _move(self, action: ApprovedAction) -> None:
        source_parent, source_leaf = self._open_parent(Path(action.parameters.get("source_path", "")))
        target_parent, target_leaf = self._open_parent(Path(action.parameters.get("target_path", "")))
        source = None
        try:
            source = self._open_file(source_parent, source_leaf)
            identity = self._identity(source)
            if not self._matches(action, source): raise ValueError("source_changed_after_review")
            if os.fstat(source).st_dev != os.fstat(target_parent).st_dev: raise ValueError("cross_mount_move_unsupported")
            self._renameat2(source_parent, source_leaf, target_parent, target_leaf, self.RENAME_NOREPLACE)
            self._race_hook("move_after_rename", {"source_parent": source_parent, "source_leaf": source_leaf, "target_parent": target_parent, "target_leaf": target_leaf})
            try: target = self._open_file(target_parent, target_leaf)
            except OSError as error:
                self._linkat_empty(source, source_parent, source_leaf)
                raise ValueError("source_changed_during_move") from error
            try:
                if self._identity(target) != identity or not self._matches(action, target):
                    self._linkat_empty(source, source_parent, source_leaf)
                    raise ValueError("source_changed_during_move")
            finally: os.close(target)
        finally:
            if source is not None: os.close(source)
            os.close(source_parent); os.close(target_parent)

    def _replace(self, action: ApprovedAction, text: str | None) -> None:
        self._ensure_private_dirs()
        target_parent, target_leaf = self._open_parent(Path(action.parameters.get("target_path", "")))
        recovery_parent, recovery_leaf = self._open_parent(Path(action.parameters.get("recovery_path", "")))
        target = None; identity = None; temporary = f".{target_leaf}.all-is-one-{action.id}.tmp"
        try:
            target = self._open_file(target_parent, target_leaf); identity = self._identity(target)
            self._ensure_emergency_durable(target, identity, action)
            original = self._read_fd(target, self.MAX_EDIT_BYTES); original.decode("utf-8")
            if sha256(original).hexdigest() != action.parameters.get("original_sha256") or str(len(original)) != action.parameters.get("original_bytes"): raise ValueError("source_changed_after_review")
            self._write_exclusive(target_parent, temporary, self._payload(action, text))
            try:
                self._renameat2(target_parent, temporary, target_parent, target_leaf, self.RENAME_EXCHANGE)
                self._race_hook("replace_after_exchange", {"target_parent": target_parent, "target_leaf": target_leaf, "temporary": temporary, "recovery_parent": recovery_parent, "recovery_leaf": recovery_leaf})
                displaced = self._open_file(target_parent, temporary)
                try:
                    if self._identity(displaced) != identity or self._read_fd(displaced, self.MAX_EDIT_BYTES) != original:
                        self._restore_original_link(target, target_parent, target_leaf, action, text)
                        raise ValueError("source_changed_during_edit")
                finally: os.close(displaced)
                try: self._renameat2(target_parent, temporary, recovery_parent, recovery_leaf, self.RENAME_NOREPLACE)
                except Exception:
                    self._renameat2(target_parent, temporary, target_parent, target_leaf, self.RENAME_EXCHANGE); raise
                self._race_hook("replace_after_recovery", {"target_parent": target_parent, "target_leaf": target_leaf, "recovery_parent": recovery_parent, "recovery_leaf": recovery_leaf})
                recovery = self._open_file(recovery_parent, recovery_leaf)
                try:
                    if self._identity(recovery) != identity or self._read_fd(recovery, self.MAX_EDIT_BYTES) != original:
                        self._restore_original_link(target, target_parent, target_leaf, action, text)
                        raise ValueError("recovery_identity_mismatch")
                finally: os.close(recovery)
            except Exception:
                raise
        except Exception as operation_error:
            if target is not None and identity is not None:
                try:
                    location = self._ensure_original_durable(
                        target,
                        identity,
                        target_parent,
                        target_leaf,
                        recovery_parent,
                        recovery_leaf,
                        action,
                    )
                except Exception as recovery_error:
                    raise OSError(errno.EIO, "edit_recovery_failure") from recovery_error
                if location != "target":
                    raise ValueError(f"edit_recovery_retained:{location}") from operation_error
            raise
        finally:
            if target is not None: os.close(target)
            os.close(target_parent); os.close(recovery_parent)

    def _trash(self, action: ApprovedAction) -> None:
        evidence_id = action.parameters.get("evidence_id", "")
        if not self._HEX_ID.fullmatch(evidence_id): raise ValueError("invalid_disposal_evidence_id")
        source_path = Path(action.parameters.get("target_path", "")); trash_path = Path(action.parameters.get("trash_path", ""))
        if trash_path.parent != self._trash_files: raise ValueError("invalid_trash_contract")
        self._ensure_private_dirs()
        source_parent, source_leaf = self._open_parent(source_path); trash_parent, trash_leaf = self._open_parent(trash_path)
        info_parent, info_leaf = self._open_parent(self._trash_info / f"{trash_leaf}.trashinfo"); evidence_parent, evidence_leaf = self._open_parent(self._evidence / f"{evidence_id}.json")
        source = evidence = None
        try:
            source = self._open_file(source_parent, source_leaf); manifest = self._manifest_fd(source)
            if (action.parameters.get("source_manifest_sha256"), action.parameters.get("source_item_count"), action.parameters.get("source_bytes")) != (manifest[0], str(manifest[1]), str(manifest[2])): raise ValueError("source_changed_after_review")
            if os.fstat(source).st_dev != os.fstat(trash_parent).st_dev: raise ValueError("cross_mount_trash_unsupported")
            info = self._trashinfo(source_path); info_hash = sha256(info).hexdigest()
            record = {"version": 1, "state": "prepared", "evidence_id": evidence_id, "approved_action_id": action.id, "original_path": str(source_path), "trash_path": str(trash_path), "manifest_sha256": manifest[0], "item_count": manifest[1], "byte_count": manifest[2], "trashinfo_sha256": info_hash}
            self._write_exclusive(info_parent, info_leaf, info)
            evidence = self._write_exclusive_open(evidence_parent, evidence_leaf, self._record_bytes(record))
            self._race_hook("trash_before_rename", {"source_parent": source_parent, "source_leaf": source_leaf, "trash_parent": trash_parent, "trash_leaf": trash_leaf})
            try:
                self._renameat2(source_parent, source_leaf, trash_parent, trash_leaf, self.RENAME_NOREPLACE)
            except Exception:
                record["state"] = "failed"
                self._rewrite_fd(evidence, self._record_bytes(record), self.MAX_EVIDENCE_BYTES)
                raise
            trashed = self._open_file(trash_parent, trash_leaf)
            try:
                if self._identity(trashed) != self._identity(source) or self._manifest_fd(trashed) != manifest:
                    self._linkat_empty(source, source_parent, source_leaf)
                    record["state"] = "failed"
                    self._rewrite_fd(evidence, self._record_bytes(record), self.MAX_EVIDENCE_BYTES)
                    raise ValueError("trash_identity_mismatch")
            finally: os.close(trashed)
            record["state"] = "active"
            self._rewrite_fd(evidence, self._record_bytes(record), self.MAX_EVIDENCE_BYTES)
        finally:
            if source is not None: os.close(source)
            if evidence is not None: os.close(evidence)
            for descriptor in (source_parent, trash_parent, info_parent, evidence_parent): os.close(descriptor)

    def _restore(self, action: ApprovedAction) -> None:
        evidence_id = action.parameters.get("evidence_id", "")
        if not self._HEX_ID.fullmatch(evidence_id): raise ValueError("invalid_disposal_evidence_id")
        evidence_parent, evidence_leaf = self._open_parent(self._evidence / f"{evidence_id}.json"); evidence = None
        try:
            evidence = self._open_file_rw(evidence_parent, evidence_leaf)
            if stat.S_IMODE(os.fstat(evidence).st_mode) != 0o600: raise ValueError("invalid_disposal_evidence_file")
            record = json.loads(self._read_fd(evidence, self.MAX_EVIDENCE_BYTES).decode("utf-8")); self._validate_record(action, evidence_id, record)
            trash_path = Path(record["trash_path"]); restore_path = Path(record["original_path"])
            trash_parent, trash_leaf = self._open_parent(trash_path); restore_parent, restore_leaf = self._open_parent(restore_path); info_parent, info_leaf = self._open_parent(self._trash_info / f"{trash_leaf}.trashinfo")
            trash = info = None
            try:
                trash = self._open_file(trash_parent, trash_leaf); manifest = self._manifest_fd(trash)
                if (record["manifest_sha256"], str(record["item_count"]), str(record["byte_count"])) != (manifest[0], str(manifest[1]), str(manifest[2])): raise ValueError("trashed_content_evidence_mismatch")
                info = self._open_file(info_parent, info_leaf); info_bytes = self._read_fd(info, self.MAX_TRASHINFO_BYTES)
                if sha256(info_bytes).hexdigest() != record["trashinfo_sha256"] or not self._valid_trashinfo(info_bytes, restore_path): raise ValueError("trashinfo_evidence_mismatch")
                if os.fstat(trash).st_dev != os.fstat(restore_parent).st_dev: raise ValueError("cross_mount_restore_unsupported")
                identity = self._identity(trash); self._renameat2(trash_parent, trash_leaf, restore_parent, restore_leaf, self.RENAME_NOREPLACE)
                self._race_hook("restore_after_rename", {"trash_parent": trash_parent, "trash_leaf": trash_leaf, "restore_parent": restore_parent, "restore_leaf": restore_leaf})
                restored = self._open_file(restore_parent, restore_leaf)
                try:
                    if self._identity(restored) != identity or self._manifest_fd(restored) != manifest:
                        self._linkat_empty(trash, trash_parent, trash_leaf)
                        raise ValueError("restore_identity_mismatch")
                finally: os.close(restored)
                record["state"] = "consumed"
                record["consumed_by_action_id"] = action.id
                self._rewrite_fd(evidence, self._record_bytes(record), self.MAX_EVIDENCE_BYTES)
            finally:
                if trash is not None: os.close(trash)
                if info is not None: os.close(info)
                for descriptor in (trash_parent, restore_parent, info_parent): os.close(descriptor)
        finally:
            if evidence is not None: os.close(evidence)
            os.close(evidence_parent)

    @staticmethod
    def _validate_record(action: ApprovedAction, evidence_id: str, record: object) -> None:
        if not isinstance(record, dict): raise ValueError("invalid_disposal_evidence")
        try: item_count = int(action.parameters.get("source_item_count", "-1")); byte_count = int(action.parameters.get("source_bytes", "-1"))
        except ValueError as error: raise ValueError("invalid_restore_contract") from error
        expected = {"evidence_id": evidence_id, "approved_action_id": action.parameters.get("disposal_action_id"), "original_path": action.parameters.get("restore_path"), "trash_path": action.parameters.get("trash_path"), "manifest_sha256": action.parameters.get("source_manifest_sha256"), "item_count": item_count, "byte_count": byte_count, "trashinfo_sha256": action.parameters.get("trashinfo_sha256")}
        if record.get("version") != 1 or record.get("state") != "active" or any(record.get(key) != value for key, value in expected.items()): raise ValueError("restore_evidence_mismatch")

    @staticmethod
    def _trashinfo(source: Path) -> bytes:
        timestamp = datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S")
        return f"[Trash Info]\nPath={quote(str(source), safe='/')}\nDeletionDate={timestamp}\n".encode()

    @staticmethod
    def _valid_trashinfo(value: bytes, source: Path) -> bool:
        try: lines = value.decode().splitlines()
        except UnicodeDecodeError: return False
        return len(lines) == 3 and lines[0] == "[Trash Info]" and lines[1] == f"Path={quote(str(source), safe='/')}" and re.fullmatch(r"DeletionDate=\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", lines[2]) is not None

    def _ensure_private_dirs(self) -> None:
        for path in (self._trash_files, self._trash_info, self._evidence, self._recovery):
            self._ensure_private_path(path)

    def _ensure_private_path(self, path: Path) -> None:
        try: parts = path.absolute().relative_to(self._home).parts
        except ValueError as error: raise ValueError("private_path_outside_home") from error
        current = os.open(self._home, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for index, component in enumerate(parts):
                try: os.mkdir(component, 0o700, dir_fd=current)
                except FileExistsError: pass
                following = os.open(component, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=current)
                info = os.fstat(following)
                if info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) & 0o022 or (index == len(parts) - 1 and stat.S_IMODE(info.st_mode) & 0o077):
                    os.close(following); raise ValueError("private_state_directory_is_not_private")
                os.close(current); current = following
        finally: os.close(current)

    @staticmethod
    def _renameat2(old_parent: int, old_name: str, new_parent: int, new_name: str, flags: int) -> None:
        library = ctypes.CDLL(None, use_errno=True); function = getattr(library, "renameat2", None)
        if function is None: raise ValueError("renameat2_noreplace_unavailable")
        function.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]; function.restype = ctypes.c_int
        if function(old_parent, os.fsencode(old_name), new_parent, os.fsencode(new_name), flags) != 0:
            error = ctypes.get_errno(); raise OSError(error, os.strerror(error))

    @staticmethod
    def _identity(descriptor: int) -> tuple[int, int, int]:
        info = os.fstat(descriptor); return info.st_dev, info.st_ino, stat.S_IFMT(info.st_mode)

    @staticmethod
    def _payload(action: ApprovedAction, text: str | None) -> bytes:
        if text is None: raise ValueError("missing_one_use_text_payload")
        encoded = text.encode()
        if sha256(encoded).hexdigest() != action.parameters.get("payload_sha256") or str(len(encoded)) != action.parameters.get("payload_bytes"): raise ValueError("payload_evidence_mismatch")
        return encoded

    @staticmethod
    def _read_fd(descriptor: int, maximum: int) -> bytes:
        if maximum <= 0 or os.fstat(descriptor).st_size > maximum: raise ValueError("descriptor_read_exceeds_bound")
        os.lseek(descriptor, 0, os.SEEK_SET); output = bytearray()
        while True:
            chunk = os.read(descriptor, 1_048_576)
            if not chunk: return bytes(output)
            output.extend(chunk)
            if len(output) > maximum: raise ValueError("descriptor_read_exceeds_bound")

    @staticmethod
    def _linkat_empty(source_fd: int, target_parent: int, target_leaf: str) -> None:
        library = ctypes.CDLL(None, use_errno=True); function = getattr(library, "linkat", None)
        if function is None: raise ValueError("linkat_empty_path_unavailable")
        function.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]; function.restype = ctypes.c_int
        if function(source_fd, b"", target_parent, os.fsencode(target_leaf), 0x1000) != 0:
            error = ctypes.get_errno(); raise OSError(error, os.strerror(error))

    def _restore_original_link(self, original_fd: int, target_parent: int, target_leaf: str, action: ApprovedAction, text: str | None) -> None:
        try: current = self._open_file(target_parent, target_leaf)
        except OSError: current = None
        if current is not None:
            os.close(current)
            raise ValueError("rollback_requires_manual_recovery")
        self._linkat_empty(original_fd, target_parent, target_leaf)

    def _ensure_original_durable(
        self,
        original_fd: int,
        original_identity: tuple[int, int, int],
        target_parent: int,
        target_leaf: str,
        recovery_parent: int,
        recovery_leaf: str,
        action: ApprovedAction,
    ) -> str:
        if self._name_has_identity(target_parent, target_leaf, original_identity):
            return "target"
        if self._name_has_identity(recovery_parent, recovery_leaf, original_identity):
            return "reviewed_recovery"
        try:
            self._linkat_empty(original_fd, recovery_parent, recovery_leaf)
        except OSError:
            pass
        if self._name_has_identity(recovery_parent, recovery_leaf, original_identity):
            return "reviewed_recovery"

        emergency_leaf = self._ensure_emergency_durable(original_fd, original_identity, action)
        return f"emergency:{emergency_leaf}"

    def _ensure_emergency_durable(
        self,
        original_fd: int,
        original_identity: tuple[int, int, int],
        action: ApprovedAction,
    ) -> str:
        emergency_leaf = self._emergency_recovery_leaf(action)
        emergency_parent, opened_leaf = self._open_parent(self._recovery / emergency_leaf)
        try:
            if self._name_has_identity(emergency_parent, opened_leaf, original_identity):
                return emergency_leaf
            try:
                self._linkat_empty(original_fd, emergency_parent, opened_leaf)
            except OSError:
                pass
            if self._name_has_identity(emergency_parent, opened_leaf, original_identity):
                return emergency_leaf
        finally:
            os.close(emergency_parent)
        raise ValueError("no_exact_durable_original_link")

    @classmethod
    def _name_has_identity(cls, parent: int, leaf: str, expected: tuple[int, int, int]) -> bool:
        try:
            descriptor = cls._open_file(parent, leaf)
        except (OSError, ValueError):
            return False
        try:
            return cls._identity(descriptor) == expected
        finally:
            os.close(descriptor)

    @staticmethod
    def _emergency_recovery_leaf(action: ApprovedAction) -> str:
        action_hash = sha256(action.id.encode("utf-8")).hexdigest()
        return f"emergency-{action_hash}.recovery"

    def _write_exclusive_open(self, parent: int, leaf: str, content: bytes) -> int:
        descriptor = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_RDWR | os.O_NOFOLLOW, 0o600, dir_fd=parent)
        try:
            self._race_hook("write_after_open", {"parent": parent, "leaf": leaf, "descriptor": descriptor})
            offset = 0
            while offset < len(content): offset += os.write(descriptor, content[offset:])
            os.fsync(descriptor)
        except Exception:
            os.close(descriptor)
            raise
        return descriptor

    def _write_exclusive(self, parent: int, leaf: str, content: bytes) -> None:
        descriptor = self._write_exclusive_open(parent, leaf, content)
        os.close(descriptor)

    @staticmethod
    def _record_bytes(record: dict[str, object]) -> bytes:
        return json.dumps(record, sort_keys=True, separators=(",", ":")).encode()

    @classmethod
    def _rewrite_fd(cls, descriptor: int, content: bytes, maximum: int) -> None:
        if len(content) > maximum: raise ValueError("descriptor_write_exceeds_bound")
        os.ftruncate(descriptor, 0); os.lseek(descriptor, 0, os.SEEK_SET); offset = 0
        while offset < len(content): offset += os.write(descriptor, content[offset:])
        os.fsync(descriptor)

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
