"""High-level macOS Use request mapping; it neither authenticates nor executes."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import ActionImpact, CoreDecision, EvaluationRequest
from Core.Identity.identity import AuthenticationContext
from Integrations.macOS.use_integration import MacOSUseIntegration


class MacOSUseAction(StrEnum):
    OPEN_APPLICATION = "macos.application.open"
    REVEAL_IN_FINDER = "macos.finder.reveal"
    OPEN_DOCUMENT = "macos.document.open"


@dataclass(frozen=True, slots=True)
class MacOSUseRequest:
    """An explicit, bounded user intent that has no executable behaviour itself."""

    action: MacOSUseAction
    target_path: str | None = None
    application_path: str | None = None
    source: str = "interaction"


class MacOSUseSkill:
    """Map a small set of direct macOS intents into Core-evaluated proposals."""

    def propose(
        self,
        core: Core,
        request: MacOSUseRequest,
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
        integration: MacOSUseIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        """Consume exactly one authorisation, execute it, then return evidence to Core."""
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result

    @staticmethod
    def _parameters_for(core: Core, request: MacOSUseRequest) -> tuple[dict[str, str], str]:
        if not request.source.strip():
            raise ValueError("macOS Use requests require an explicit source.")
        if request.action is MacOSUseAction.OPEN_APPLICATION:
            application = MacOSUseSkill._known_application(core, request.application_path)
            return {"application_path": application}, "applications"
        if request.action is MacOSUseAction.REVEAL_IN_FINDER:
            return {"target_path": MacOSUseSkill._existing_target(request.target_path)}, "filesystem"
        if request.action is MacOSUseAction.OPEN_DOCUMENT:
            target = MacOSUseSkill._existing_target(request.target_path)
            if request.application_path:
                return {
                    "target_path": target,
                    "application_path": MacOSUseSkill._known_application(core, request.application_path),
                }, "applications"
            return {"target_path": target}, "filesystem"
        raise ValueError("Unsupported macOS Use action.")

    @staticmethod
    def _known_application(core: Core, application_path: str | None) -> str:
        if not application_path:
            raise ValueError("Application opening requires an explicit application path.")
        candidate = Path(application_path)
        if not candidate.is_absolute() or not candidate.exists() or candidate.suffix.lower() != ".app":
            raise ValueError("Application path must be an existing absolute .app bundle.")
        resolved = str(candidate.resolve())
        capability = core.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        known_paths = {str(Path(str(item.get("path", ""))).resolve()) for item in catalog if item.get("path")}
        if resolved not in known_paths:
            raise ValueError("The application is not present in Platform Discovery's application catalog.")
        return resolved

    @staticmethod
    def _existing_target(target_path: str | None) -> str:
        if not target_path:
            raise ValueError("This macOS Use action requires an explicit target path.")
        candidate = Path(target_path)
        if not candidate.is_absolute() or not candidate.exists():
            raise ValueError("Target path must be an existing absolute path.")
        return str(candidate.resolve())
