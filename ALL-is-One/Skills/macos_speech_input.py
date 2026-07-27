"""Core-governed explicit request for macOS speech-input permission."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.speech_input_permission_integration import MacOSSpeechInputPermissionIntegration


@dataclass(frozen=True, slots=True)
class MacOSSpeechInputPermissionRequest:
    locale: str = "hu_HU"
    authentication: AuthenticationContext | None = None


class MacOSSpeechInputPermissionSkill:
    """Prepare, but never silently request, the two macOS input permissions."""

    ACTION = "macos.speech.request_input_access"

    def propose(self, core: Core, request: MacOSSpeechInputPermissionRequest) -> CoreDecision:
        capability = core.runtime.capabilities.get("speech_input_permission")
        if capability is None:
            raise ValueError("macOS speech input facts are unavailable in Platform Discovery.")
        details = capability.details
        if details.get("status") == "ready_for_explicit_integration":
            raise ValueError("macOS speech input is already authorized; no permission request is needed.")
        if details.get("status") == "permission_denied":
            raise ValueError("macOS speech input permission is denied and must be changed in System Settings.")
        if details.get("status") != "permission_not_determined":
            raise ValueError("macOS speech input is not ready for an explicit permission request.")
        supported = details.get("supported_locales", ())
        if request.locale not in supported:
            raise ValueError("The requested speech-input locale is not supported by macOS.")
        return core.propose_operation(
            OperationRequest(self.ACTION, "skill.macos_speech_input", {"locale": request.locale}, request.authentication)
        )

    @staticmethod
    def execute(
        core: Core, approved_action_id: str, integration: MacOSSpeechInputPermissionIntegration
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumed = core.consume_approved_action(approved_action_id)
        if consumed.approved_action is None:
            return consumed, None
        result = integration.execute(consumed.approved_action)
        core.record_action_execution(result)
        return consumed, result
