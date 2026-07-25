"""High-level Windows Use request mapping; it neither authenticates nor executes."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import ActionImpact, CoreDecision, EvaluationRequest
from Core.Identity.identity import AuthenticationContext
from Integrations.windows.use_integration import WindowsUseIntegration


class WindowsUseAction(StrEnum):
    OPEN_APPLICATION = "windows.application.open"
    REVEAL_IN_EXPLORER = "windows.explorer.reveal"
    OPEN_DOCUMENT = "windows.document.open"


@dataclass(frozen=True, slots=True)
class WindowsUseRequest:
    """An explicit, bounded user intent with no executable behaviour itself."""

    action: WindowsUseAction
    target_path: str | None = None
    application_path: str | None = None
    source: str = "interaction"


class WindowsUseSkill:
    """Map direct Windows visual-use intents into Core-evaluated proposals."""

    def propose(
        self,
        core: Core,
        request: WindowsUseRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        parameters, capability = self._parameters_for(core, request)
        return core.evaluate(
            EvaluationRequest.from_user_request(
                source=request.source,
                requested_action=request.action.value,
                capability=capability,
                impact=ActionImpact.LOCAL,
                action_parameters=parameters,
                authentication=authentication,
            )
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: WindowsUseIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        """Consume exactly one authorisation, execute it, then return evidence to Core."""
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _parameters_for(core: Core, request: WindowsUseRequest) -> tuple[dict[str, str], str]:
        if not request.source.strip():
            raise ValueError("Windows Use requests require an explicit source.")
        if request.action is WindowsUseAction.OPEN_APPLICATION:
            return {"application_path": WindowsUseSkill._known_application(core, request.application_path)}, "applications"
        if request.action is WindowsUseAction.REVEAL_IN_EXPLORER:
            return {"target_path": WindowsUseSkill._existing_target(request.target_path)}, "filesystem"
        if request.action is WindowsUseAction.OPEN_DOCUMENT:
            return {"target_path": WindowsUseSkill._existing_document(request.target_path)}, "filesystem"
        raise ValueError("Unsupported Windows Use action.")

    @staticmethod
    def _known_application(core: Core, application_path: str | None) -> str:
        if not application_path:
            raise ValueError("Application opening requires an explicit application path.")
        candidate = Path(application_path)
        if not candidate.is_absolute() or not candidate.is_file() or candidate.suffix.lower() != ".exe":
            raise ValueError("Application path must be an existing absolute .exe file.")
        resolved = str(candidate.resolve())
        capability = core.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        known_paths = {str(item.get("launch_path")) for item in catalog if item.get("launch_path")}
        if resolved not in known_paths:
            raise ValueError("The application is not present in Platform Discovery's executable catalog.")
        return resolved

    @staticmethod
    def _existing_target(target_path: str | None) -> str:
        if not target_path:
            raise ValueError("This Windows Use action requires an explicit target path.")
        candidate = Path(target_path)
        if not candidate.is_absolute() or not candidate.exists():
            raise ValueError("Target path must be an existing absolute path.")
        return str(candidate.resolve())

    @staticmethod
    def _existing_document(target_path: str | None) -> str:
        target = Path(WindowsUseSkill._existing_target(target_path))
        if not target.is_file() or not WindowsUseIntegration.is_document_target(target):
            raise ValueError("Document opening requires an existing non-executable document file.")
        return str(target)
