"""Core-routed Windows Recycle Bin and evidence-bound restore boundary."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from hashlib import sha256
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.file_disposal_evidence import FileDisposalEvidenceRegistry
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.windows.file_disposition_integration import WindowsFileDispositionIntegration


class WindowsFileDispositionAction(StrEnum):
    RECYCLE = "windows.files.recycle"
    RESTORE = "windows.files.restore_from_recycle_bin"


@dataclass(frozen=True, slots=True)
class WindowsFileDispositionRequest:
    action: WindowsFileDispositionAction
    target_path: str | None = None
    evidence_id: str | None = None
    source: str = "interaction"


class WindowsFileDispositionSkill:
    def __init__(self, evidence: FileDisposalEvidenceRegistry) -> None:
        self._evidence = evidence

    def propose(self, core: Core, request: WindowsFileDispositionRequest,
                authentication: AuthenticationContext) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File disposition requests require an explicit source.")
        if request.action is WindowsFileDispositionAction.RECYCLE:
            target = self._existing(request.target_path)
            parameters = {"target_path": str(target)}
            if target.is_file():
                content = target.read_bytes()
                parameters.update(target_sha256=sha256(content).hexdigest(),
                                  target_bytes=str(len(content)))
        elif request.action is WindowsFileDispositionAction.RESTORE:
            if not request.evidence_id:
                raise ValueError("Restore requires disposal evidence.")
            evidence = self._evidence.preview(
                request.evidence_id, owner_id=authentication.identity_id
            )
            parameters = dict(evidence.parameters())
        else:
            raise ValueError("Unsupported Windows file disposition action.")
        return core.propose_operation(OperationRequest(
            request.action.value, request.source, parameters, authentication
        ))

    def execute(self, core: Core, action_id: str,
                integration: WindowsFileDispositionIntegration,
                authentication: AuthenticationContext,
                ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        action = consumable.approved_action
        if action.action == WindowsFileDispositionAction.RESTORE.value:
            status, _ = self._evidence.consume(
                action.parameters.get("evidence_id", ""), owner_id=authentication.identity_id,
                original_path=action.parameters.get("original_path", ""),
            )
            if status.value != "consumable":
                result = ActionExecutionResult(
                    action.id, action.action, action.capability, action.parameters,
                    ActionExecutionStatus.NOT_EXECUTABLE,
                    f"Disposal evidence is not consumable: {status.value}.",
                )
                core.record_action_execution(result)
                return consumable, result
        result = integration.execute(action, owner_id=authentication.identity_id)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _existing(value: str | None) -> Path:
        if not value:
            raise ValueError("Recycle requires an explicit existing path.")
        path = Path(value)
        if not path.is_absolute() or path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError("Recycle target must be an existing non-link file or folder.")
        return path.resolve()
