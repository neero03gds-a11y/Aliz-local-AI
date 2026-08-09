"""High-level Linux Use mapping; it neither authenticates nor self-authorizes."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import os
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.linux.use_integration import LinuxUseIntegration


class LinuxUseAction(StrEnum):
    OPEN_APPLICATION = "linux.application.open"
    REVEAL_FOLDER = "linux.file_manager.reveal"
    OPEN_DOCUMENT = "linux.document.open"


@dataclass(frozen=True, slots=True)
class LinuxUseRequest:
    action: LinuxUseAction
    target_path: str | None = None
    application_path: str | None = None
    source: str = "interaction"


class LinuxUseSkill:
    """Map bounded Linux desktop intents into Core-evaluated proposals."""

    def propose(self, core: Core, request: LinuxUseRequest, authentication: AuthenticationContext) -> CoreDecision:
        return core.propose_operation(OperationRequest(
            request.action.value, request.source, self._parameters_for(core, request), authentication,
        ))

    def execute(self, core: Core, action_id: str, integration: LinuxUseIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _parameters_for(core: Core, request: LinuxUseRequest) -> dict[str, str]:
        if not request.source.strip():
            raise ValueError("Linux Use requests require an explicit source.")
        if request.action is LinuxUseAction.OPEN_APPLICATION:
            return {"application_path": LinuxUseSkill._known_application(core, request.application_path)}
        if request.action is LinuxUseAction.REVEAL_FOLDER:
            target = Path(LinuxUseSkill._existing_target(request.target_path))
            if not target.is_dir():
                raise ValueError("Folder reveal requires an existing folder.")
            return {"target_path": str(target)}
        if request.action is LinuxUseAction.OPEN_DOCUMENT:
            target = Path(LinuxUseSkill._existing_target(request.target_path))
            if not target.is_file() or not LinuxUseIntegration.is_document_target(target):
                raise ValueError("Document opening requires an existing non-executable document file.")
            return {"target_path": str(target)}
        raise ValueError("Unsupported Linux Use action.")

    @staticmethod
    def _known_application(core: Core, application_path: str | None) -> str:
        if not application_path:
            raise ValueError("Application opening requires an explicit executable path.")
        candidate = Path(application_path)
        if not candidate.is_absolute() or not candidate.is_file() or not os.access(candidate, os.X_OK):
            raise ValueError("Application path must be an existing absolute executable file.")
        resolved = str(candidate.resolve())
        capability = core.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        known_paths = {str(Path(str(item.get("launch_path", ""))).resolve()) for item in catalog if item.get("launch_path")}
        if resolved not in known_paths:
            raise ValueError("The application is not present in Platform Discovery's application catalog.")
        return resolved

    @staticmethod
    def _existing_target(target_path: str | None) -> str:
        if not target_path:
            raise ValueError("This Linux Use action requires an explicit target path.")
        candidate = Path(target_path)
        if not candidate.is_absolute() or not candidate.exists():
            raise ValueError("Target path must be an existing absolute path.")
        return str(candidate.resolve())
