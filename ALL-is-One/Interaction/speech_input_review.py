"""Visible review for one macOS speech-input system permission request."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AuthenticationContext
from Core.session_safety import SessionSafetyState
from Integrations.macOS.speech_input_permission_integration import MacOSSpeechInputPermissionIntegration
from Interaction.action_review import ActionReviewResponse, ActionReviewStatus
from Skills.macos_speech_input import MacOSSpeechInputPermissionRequest, MacOSSpeechInputPermissionSkill


@dataclass(frozen=True, slots=True)
class _Owner:
    status: ActionReviewStatus
    message: str
    reason: str | None = None
    authentication: AuthenticationContext | None = None

    def display(self) -> dict[str, str | None]:
        return {"status": self.status.value, "human_message": self.message, "reason": self.reason,
                "assurance": self.authentication.assurance.name.lower() if self.authentication else None}


class MacOSSpeechInputReviewService:
    def __init__(self, *, skill: MacOSSpeechInputPermissionSkill | None = None,
                 integration: MacOSSpeechInputPermissionIntegration | None = None) -> None:
        self._skill = skill or MacOSSpeechInputPermissionSkill()
        self._integration = integration or MacOSSpeechInputPermissionIntegration()

    def catalog(self, core: Core) -> dict[str, object]:
        capability = core.runtime.capabilities.get("speech_input")
        details: Mapping[str, object] = capability.details if capability is not None else {}
        return {"status": details.get("status", "unavailable"), "microphone_authorization": details.get("microphone_authorization", "unknown"),
                "speech_recognition_authorization": details.get("speech_recognition_authorization", "unknown"),
                "preferred_locale": details.get("preferred_locale", "hu_HU"), "preferred_locale_available": details.get("preferred_locale_available", False),
                "owner_context": self._owner(core).display(), "policy_level": "medium"}

    def propose(self, core: Core, *, locale: str) -> ActionReviewResponse:
        # A click on this loopback-only review control is itself an explicit
        # local user action.  It may activate a fresh, still-unknown session,
        # but must never override a lock- or user-imposed restriction.
        if core.session_safety.snapshot.state is SessionSafetyState.UNKNOWN:
            core.resume_local_session("local_web_speech_input_review")
        owner = self._owner(core)
        if owner.authentication is None:
            return ActionReviewResponse(owner.status, owner.message, reason=owner.reason)
        try:
            decision = self._skill.propose(core, MacOSSpeechInputPermissionRequest(locale, owner.authentication))
        except ValueError as error:
            return self._failed(str(error))
        proposal = decision.action_proposal
        if proposal is None:
            return ActionReviewResponse(ActionReviewStatus.REJECTED, "A rendszerengedély nem készíthető elő.", decision_id=decision.id, reason=decision.reason)
        return ActionReviewResponse(ActionReviewStatus.PROPOSED, "A macOS a mikrofonhoz és a beszédfelismeréshez külön rendszerengedélyt kérhet. Hangfelvétel még nem indul.", decision_id=decision.id, action=proposal.action, capability=proposal.capability, parameters=proposal.parameters)

    def approve_and_execute(self, core: Core, decision_id: str) -> ActionReviewResponse:
        owner = self._owner(core)
        if owner.authentication is None:
            return ActionReviewResponse(owner.status, owner.message, reason=owner.reason)
        issued = core.approve_action(decision_id, ExplicitActionApproval(decision_id, owner.authentication.identity_id, "local_web_speech_input_review"))
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        consumed, result = self._skill.execute(core, issued.approved_action.id, self._integration)
        if consumed.approved_action is None or result is None:
            return self._failed(consumed.reason)
        if result.status is ActionExecutionStatus.SUCCESS:
            return ActionReviewResponse(ActionReviewStatus.EXECUTED, "A macOS rendszerengedély-kérése elindult. Hangfelvétel nem indult.", decision_id=decision_id)
        return self._failed(result.reason)

    @staticmethod
    def _owner(core: Core) -> _Owner:
        service = core.local_platform_authentication
        if service is None:
            return _Owner(ActionReviewStatus.UNAVAILABLE, "A helyi tulajdonosi kontextus nem elérhető.", "local_platform_authentication_not_configured")
        snapshot = service.inspect()
        if snapshot.authentication is None:
            return _Owner(ActionReviewStatus.REJECTED, "Az engedélykéréshez aktív helyi tulajdonosi munkamenet kell.", snapshot.reason)
        return _Owner(ActionReviewStatus.PROPOSED, "A helyi tulajdonosi kontextus aktív; az engedélykérés külön jóváhagyást igényel.", authentication=snapshot.authentication)

    @staticmethod
    def _failed(reason: str | None) -> ActionReviewResponse:
        return ActionReviewResponse(ActionReviewStatus.FAILED, "A macOS hangbemeneti engedélye nem kérhető.", reason=reason)
