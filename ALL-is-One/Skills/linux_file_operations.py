"""Core-routed Linux safe file-operation intent boundary."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from hashlib import sha256
import json
from pathlib import Path
import re
import stat
from uuid import uuid4

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.linux.file_operations_integration import LinuxFileOperationsIntegration


class LinuxFileAction(StrEnum):
    CREATE_FILE = "linux.files.create_file"
    CREATE_TEXT_FILE = "linux.files.create_text_file"
    CREATE_FOLDER = "linux.files.create_folder"
    COPY = "linux.files.copy"
    MOVE = "linux.files.move"
    REPLACE_TEXT = "linux.files.replace_text"
    TRASH = "linux.files.trash"
    RESTORE = "linux.files.restore_from_trash"


@dataclass(frozen=True, slots=True)
class LinuxFileRequest:
    action: LinuxFileAction
    target_path: str
    source_path: str | None = None
    text: str | None = None
    evidence_id: str | None = None
    source: str = "interaction"


class LinuxFileOperationsSkill:
    MAX_EDIT_BYTES = 16 * 1_048_576
    def __init__(self, *, home_root: Path | None = None, recovery_root: Path | None = None, evidence_root: Path | None = None) -> None:
        self._home = (home_root or Path.home()).absolute()
        self._recovery = (recovery_root or self._home / ".all-is-one" / "recovery" / "file-edits").absolute()
        self._evidence = (evidence_root or self._home / ".all-is-one" / "disposals").absolute()

    def propose(self, core: Core, request: LinuxFileRequest, authentication: AuthenticationContext) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("Linux file operations require an explicit source.")
        action = request.action
        parameters: dict[str, str]
        if action in {LinuxFileAction.CREATE_FILE, LinuxFileAction.CREATE_TEXT_FILE, LinuxFileAction.CREATE_FOLDER}:
            target = self._absent(request.target_path)
            parameters = {"target_path": str(target)}
            if action is LinuxFileAction.CREATE_TEXT_FILE:
                if request.text is None:
                    raise ValueError("Text-file creation requires an explicit UTF-8 payload.")
                payload = core.stage_file_write_payload(target_path=str(target), owner_id=authentication.identity_id, text=request.text)
                parameters.update(payload_id=payload.id, payload_sha256=payload.sha256, payload_bytes=str(payload.byte_count))
            elif request.text is not None:
                raise ValueError("Only text-file creation accepts text.")
        elif action in {LinuxFileAction.COPY, LinuxFileAction.MOVE}:
            source = self._regular(request.source_path or "")
            target = self._absent(request.target_path)
            manifest, count, total = LinuxFileOperationsIntegration.manifest(source)
            parameters = {"source_path": str(source), "target_path": str(target), "source_manifest_sha256": manifest, "source_item_count": str(count), "source_bytes": str(total)}
        elif action is LinuxFileAction.REPLACE_TEXT:
            target = self._regular(request.target_path)
            if request.text is None:
                raise ValueError("Text replacement requires an explicit UTF-8 payload.")
            original = self._bounded_read(target, self.MAX_EDIT_BYTES)
            original.decode("utf-8")
            recovery = self._recovery / f"{uuid4().hex}-{target.name}"
            payload = core.stage_file_write_payload(target_path=str(target), owner_id=authentication.identity_id, text=request.text)
            parameters = {"target_path": str(target), "recovery_path": str(recovery), "original_sha256": sha256(original).hexdigest(), "original_bytes": str(len(original)), "payload_id": payload.id, "payload_sha256": payload.sha256, "payload_bytes": str(payload.byte_count)}
        elif action is LinuxFileAction.TRASH:
            target = self._regular(request.target_path)
            evidence_id = uuid4().hex
            trash = self._home / ".local" / "share" / "Trash" / "files" / f"{evidence_id}-{target.name}"
            manifest, count, total = LinuxFileOperationsIntegration.manifest(target)
            parameters = {"target_path": str(target), "trash_path": str(trash), "evidence_id": evidence_id, "source_manifest_sha256": manifest, "source_item_count": str(count), "source_bytes": str(total)}
        elif action is LinuxFileAction.RESTORE:
            if not request.evidence_id or re.fullmatch(r"[0-9a-f]{32}", request.evidence_id) is None:
                raise ValueError("Restore requires an ALL-is-One disposal evidence id.")
            evidence_file = self._evidence / f"{request.evidence_id}.json"
            try:
                info = evidence_file.lstat()
                if evidence_file.is_symlink() or not stat.S_ISREG(info.st_mode) or stat.S_IMODE(info.st_mode) != 0o600:
                    raise ValueError("Restore evidence must be one private regular file.")
                data = json.loads(evidence_file.read_text(encoding="utf-8"))
            except (OSError, ValueError, TypeError) as error:
                raise ValueError("Restore evidence is unavailable or invalid.") from error
            if not isinstance(data, dict) or data.get("version") != 1 or data.get("evidence_id") != request.evidence_id:
                raise ValueError("Restore evidence is unavailable or invalid.")
            parameters = {
                "evidence_id": request.evidence_id,
                "disposal_action_id": str(data.get("approved_action_id", "")),
                "trash_path": str(data.get("trash_path", "")),
                "restore_path": str(data.get("original_path", "")),
                "source_manifest_sha256": str(data.get("manifest_sha256", "")),
                "source_item_count": str(data.get("item_count", "")),
                "source_bytes": str(data.get("byte_count", "")),
                "trashinfo_sha256": str(data.get("trashinfo_sha256", "")),
            }
        else:
            raise ValueError("Unsupported Linux file operation.")
        return core.propose_operation(OperationRequest(action.value, request.source, parameters, authentication))

    @staticmethod
    def execute(core: Core, action_id: str, integration: LinuxFileOperationsIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        text = None
        if consumable.approved_action.action in {LinuxFileAction.CREATE_TEXT_FILE.value, LinuxFileAction.REPLACE_TEXT.value}:
            try:
                text = core.consume_file_write_payload(consumable.approved_action)
            except ValueError as error:
                result = ActionExecutionResult(consumable.approved_action.id, consumable.approved_action.action, consumable.approved_action.capability, consumable.approved_action.parameters, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
                core.record_action_execution(result)
                return consumable, result
        result = integration.execute(consumable.approved_action, text=text)
        core.record_action_execution(result)
        return consumable, result

    def _member(self, path: Path) -> Path:
        resolved = path.resolve()
        if resolved != self._home and self._home not in resolved.parents:
            raise ValueError("Linux file operations are restricted below the configured home root.")
        return resolved

    def _existing(self, value: str | None) -> Path:
        if not value or not value.strip():
            raise ValueError("An exact source path is required.")
        path = Path(value)
        if not path.is_absolute() or path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError("Source must be an existing non-symlink file or folder.")
        resolved = self._member(path)
        if resolved == self._home:
            raise ValueError("The configured home root itself cannot be a source.")
        return resolved

    def _regular(self, value: str) -> Path:
        path = self._existing(value)
        if not path.is_file():
            raise ValueError("Text replacement requires a regular file.")
        return path

    def _absent(self, value: str) -> Path:
        path = Path(value)
        if not value.strip() or not path.is_absolute() or path.exists() or not path.parent.is_dir() or path.name in {"", ".", ".."}:
            raise ValueError("Target must be an absent exact path with an existing parent.")
        parent = self._member(path.parent)
        if path.parent.is_symlink():
            raise ValueError("Target parent cannot be a symlink.")
        return parent / path.name

    @staticmethod
    def _bounded_read(path: Path, maximum: int) -> bytes:
        if path.stat().st_size > maximum:
            raise ValueError("Recoverable text editing is limited to 16 MiB.")
        with path.open("rb") as stream:
            content = stream.read(maximum + 1)
        if len(content) > maximum:
            raise ValueError("Recoverable text editing is limited to 16 MiB.")
        return content
