"""Native Windows Recycle Bin disposal and evidence-bound restore."""

from __future__ import annotations

import ctypes
import os
import platform
import unicodedata
from collections.abc import Callable
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.file_disposal_evidence import FileDisposalEvidenceRegistry


class WindowsFileDispositionIntegration:
    RECYCLE = "windows.files.recycle"
    RESTORE = "windows.files.restore_from_recycle_bin"
    REPARSE_POINT_ATTRIBUTE = 0x400
    FO_DELETE = 3
    FOF_SILENT = 0x0004
    FOF_NOCONFIRMATION = 0x0010
    FOF_ALLOWUNDO = 0x0040
    FOF_NOERRORUI = 0x0400

    def __init__(self, *, evidence: FileDisposalEvidenceRegistry,
                 recycler: Callable[[Path], tuple[Path, Path]] | None = None,
                 platform_name: str | None = None, home_root: Path | None = None) -> None:
        self._evidence = evidence
        self._recycler = recycler or self._recycle_native
        self._platform_name = platform_name or platform.system()
        self._home_root = (home_root or Path.home()).resolve()
        self._last_evidence_id: str | None = None

    @property
    def last_evidence_id(self) -> str | None:
        """Return the latest transient evidence id; it is never added to execution audit."""
        return self._last_evidence_id

    def execute(self, action: ApprovedAction, *, owner_id: str) -> ActionExecutionResult:
        if self._platform_name != "Windows":
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE,
                                "Windows file disposition is available only on Windows.")
        try:
            if action.capability != "filesystem":
                raise ValueError("The approved action capability does not match file disposition.")
            if action.action == self.RECYCLE:
                target = self._recycle_target(action)
                content_path, metadata_path = self._recycler(target)
                evidence = self._evidence.issue(
                    owner_id=owner_id, original_path=target,
                    recycled_content_path=content_path, recycled_metadata_path=metadata_path,
                )
                self._last_evidence_id = evidence.id
            elif action.action == self.RESTORE:
                self._evidence.require_consumed_match(
                    action.parameters.get("evidence_id", ""), owner_id=owner_id,
                    parameters=action.parameters,
                )
                self._restore(action)
            else:
                raise ValueError("The approved action is not supported by Windows file disposition.")
        except ValueError as error:
            return self._result(action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        except OSError as error:
            return self._result(action, ActionExecutionStatus.FAILED, str(error))
        return self._result(action, ActionExecutionStatus.SUCCESS)

    def _recycle_target(self, action: ApprovedAction) -> Path:
        value = action.parameters.get("target_path")
        if not value:
            raise ValueError("Recycle requires one exact target path.")
        target = Path(value)
        if not target.is_absolute() or not (target.is_file() or target.is_dir()):
            raise ValueError("The recycle target no longer exists.")
        resolved = target.resolve()
        self._require_home_member(resolved)
        self._reject_reparse_chain(target)
        if resolved == self._home_root:
            raise ValueError("The configured home root cannot be recycled.")
        if target.is_file():
            content = target.read_bytes()
            if sha256(content).hexdigest() != action.parameters.get("target_sha256"):
                raise ValueError("The recycle target changed after review.")
            if str(len(content)) != action.parameters.get("target_bytes"):
                raise ValueError("The reviewed target size no longer matches.")
        elif "target_sha256" in action.parameters or "target_bytes" in action.parameters:
            raise ValueError("Folder disposal cannot carry file-content evidence.")
        return resolved

    def _restore(self, action: ApprovedAction) -> None:
        original = Path(action.parameters.get("original_path", ""))
        content = Path(action.parameters.get("recycled_content_path", ""))
        metadata = Path(action.parameters.get("recycled_metadata_path", ""))
        if not all(path.is_absolute() for path in (original, content, metadata)):
            raise ValueError("Restore evidence requires exact absolute paths.")
        self._require_home_member(original)
        self._reject_reparse_chain(original.parent)
        self._reject_name_collision(original)
        if not content.exists() or not metadata.is_file():
            raise ValueError("The evidenced Recycle Bin item is no longer available.")
        if self._metadata_original_path(metadata) != str(original):
            raise ValueError("Recycle Bin metadata no longer matches the evidenced original path.")
        os.rename(content, original)
        try:
            metadata.unlink()
        except OSError:
            try:
                os.rename(original, content)
            except OSError:
                pass
            raise

    def _recycle_native(self, target: Path) -> tuple[Path, Path]:
        recycle_root = Path(target.anchor) / "$Recycle.Bin"
        before = {path for path in recycle_root.glob("*\\$I*") if path.is_file()}
        operation = _SHFILEOPSTRUCTW()
        operation.wFunc = self.FO_DELETE
        operation.pFrom = f"{target}\0\0"
        operation.fFlags = self.FOF_ALLOWUNDO | self.FOF_NOCONFIRMATION | self.FOF_SILENT | self.FOF_NOERRORUI
        result = ctypes.windll.shell32.SHFileOperationW(ctypes.byref(operation))
        if result != 0 or operation.fAnyOperationsAborted:
            raise OSError(f"Windows Recycle Bin operation failed with code {result}.")
        candidates = [path for path in recycle_root.glob("*\\$I*") if path.is_file() and path not in before]
        matches = [path for path in candidates if self._metadata_original_path(path) == str(target)]
        if len(matches) != 1:
            raise OSError("Windows did not expose one exact Recycle Bin evidence item.")
        metadata = matches[0]
        content = metadata.with_name("$R" + metadata.name[2:])
        if not content.exists():
            raise OSError("The Recycle Bin content item is missing.")
        return content, metadata

    @staticmethod
    def _metadata_original_path(metadata: Path) -> str:
        data = metadata.read_bytes()
        if len(data) < 28 or int.from_bytes(data[:8], "little") != 2:
            raise ValueError("Unsupported Recycle Bin metadata format.")
        length = int.from_bytes(data[24:28], "little")
        raw = data[28:28 + length * 2]
        if len(raw) != length * 2:
            raise ValueError("Truncated Recycle Bin metadata.")
        return raw.decode("utf-16-le").rstrip("\0")

    def _reject_name_collision(self, target: Path) -> None:
        key = unicodedata.normalize("NFC", target.name).casefold()
        if not target.parent.is_dir():
            raise ValueError("Restore requires an existing destination folder.")
        for existing in target.parent.iterdir():
            if unicodedata.normalize("NFC", existing.name).casefold() == key:
                raise ValueError("Restore target collides with an existing Windows or Unicode name.")

    def _reject_reparse_chain(self, path: Path) -> None:
        current = path
        while True:
            try:
                attributes = current.lstat().st_file_attributes
            except AttributeError:
                attributes = self.REPARSE_POINT_ATTRIBUTE if current.is_symlink() else 0
            if attributes & self.REPARSE_POINT_ATTRIBUTE:
                raise ValueError("File disposition cannot traverse a reparse point.")
            if current == self._home_root:
                return
            if current.parent == current:
                raise ValueError("File disposition is restricted to the configured home tree.")
            current = current.parent

    def _require_home_member(self, path: Path) -> None:
        if path != self._home_root and self._home_root not in path.parents:
            raise ValueError("File disposition is restricted to the configured home tree.")

    @staticmethod
    def _result(action: ApprovedAction, status: ActionExecutionStatus,
                reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability,
                                     action.parameters, status, reason)


class _SHFILEOPSTRUCTW(ctypes.Structure):
    _fields_ = [("hwnd", ctypes.c_void_p), ("wFunc", ctypes.c_uint),
                ("pFrom", ctypes.c_wchar_p), ("pTo", ctypes.c_wchar_p),
                ("fFlags", ctypes.c_ushort), ("fAnyOperationsAborted", ctypes.c_int),
                ("hNameMappings", ctypes.c_void_p), ("lpszProgressTitle", ctypes.c_wchar_p)]
