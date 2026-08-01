"""User-intent boundary for recoverable macOS file removal and restoration."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.file_disposition_integration import MacOSFileDispositionIntegration


class MacOSFileDispositionAction(StrEnum):
    TRASH = "macos.files.trash"
    RESTORE = "macos.files.restore_from_trash"


@dataclass(frozen=True, slots=True)
class MacOSFileDispositionRequest:
    action: MacOSFileDispositionAction
    target_path: str | None = None
    trash_path: str | None = None
    restore_path: str | None = None
    source: str = "interaction"


class MacOSFileDispositionSkill:
    def propose(
        self,
        core: Core,
        request: MacOSFileDispositionRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("File disposition requests require an explicit source.")
        return core.propose_operation(
            OperationRequest(
                request.action.value,
                request.source,
                self._parameters(request),
                authentication,
            )
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: MacOSFileDispositionIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _parameters(request: MacOSFileDispositionRequest) -> dict[str, str]:
        if request.action is MacOSFileDispositionAction.TRASH:
            return {"target_path": MacOSFileDispositionSkill._existing(request.target_path)}
        if request.action is MacOSFileDispositionAction.RESTORE:
            return {
                "trash_path": MacOSFileDispositionSkill._existing(request.trash_path),
                "restore_path": MacOSFileDispositionSkill._restore_target(request.restore_path),
            }
        raise ValueError("Unsupported macOS file disposition action.")

    @staticmethod
    def _existing(value: str | None) -> str:
        if not value:
            raise ValueError("The request requires an explicit existing path.")
        path = Path(value)
        if not path.is_absolute() or not path.exists():
            raise ValueError("The request path must be existing and absolute.")
        return str(path.resolve())

    @staticmethod
    def _restore_target(value: str | None) -> str:
        if not value:
            raise ValueError("Restore requires an explicit destination path.")
        path = Path(value)
        if not path.is_absolute() or path.exists() or not path.parent.exists():
            raise ValueError("Restore destination must be absolute, absent, and have an existing parent.")
        return str(path)
