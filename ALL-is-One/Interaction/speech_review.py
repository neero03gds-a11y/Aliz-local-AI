"""Human-visible review for one bounded macOS voice preview."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AuthenticationContext
from Integrations.macOS.speech_integration import MacOSSpeechPreviewIntegration
from Interaction.action_review import ActionReviewResponse, ActionReviewStatus
from Skills.macos_speech import MacOSSpeechSkill, MacOSTextReadbackRequest, MacOSVoicePreviewRequest


@dataclass(frozen=True, slots=True)
class _OwnerContext:
    status: ActionReviewStatus
    human_message: str
    reason: str | None = None
    authentication: AuthenticationContext | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {
            "status": self.status.value,
            "human_message": self.human_message,
            "reason": self.reason,
            "assurance": self.authentication.assurance.name.lower() if self.authentication else None,
        }


class MacOSSpeechReviewService:
    """Expose a deliberate review path for an installed macOS voice sample.

    This is intentionally not text-to-speech for user or AI content.  The
    Integration can play only the locally discovered, operating-system sample
    for the selected voice after Core approval.
    """

    def __init__(
        self,
        *,
        skill: MacOSSpeechSkill | None = None,
        integration: MacOSSpeechPreviewIntegration | None = None,
    ) -> None:
        self._skill = skill or MacOSSpeechSkill()
        self._integration = integration or MacOSSpeechPreviewIntegration()

    def catalog(self, core: Core) -> dict[str, object]:
        capability = core.runtime.capabilities.get("speech_output")
        details = capability.details if capability is not None else {}
        voices = tuple(
            {
                "name": item["name"],
                "locale": item.get("locale", ""),
                "engine_id": item.get("engine_id", "macos_say"),
                "model_id": item.get("model_id"),
                "data_route": item.get("data_route", "local"),
                "supports_pitch": self._supports_pitch(item),
            }
            for item in details.get("voices", ())
            if isinstance(item, Mapping) and isinstance(item.get("name"), str)
        )
        default = details.get("default_voice", {})
        default_voice = (
            {"name": default["name"]}
            if isinstance(default, Mapping) and isinstance(default.get("name"), str)
            else None
        )
        return {
            "voices": voices,
            "default_voice": default_voice,
            "owner_context": self._authentication(core).as_dict(),
            "policy_level": "low",
            "human_message": (
                "A hangminta csak a macOS saját, helyben felismert mintamondatát játssza le. "
                "Felhasználói vagy AI-szöveg nem kerül felolvasásra."
            ),
        }

    @staticmethod
    def _supports_pitch(voice: Mapping[str, object]) -> bool:
        value = voice.get("supports_pitch", True)
        return value if isinstance(value, bool) else str(value).lower() == "true"

    def propose(self, core: Core, *, voice_name: str) -> ActionReviewResponse:
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(authentication.status, authentication.human_message, reason=authentication.reason)
        try:
            decision = self._skill.propose(
                core,
                MacOSVoicePreviewRequest(voice_name=voice_name, authentication=authentication.authentication),
            )
        except ValueError as error:
            return self._failed(str(error))
        proposal = decision.action_proposal
        if proposal is None:
            return ActionReviewResponse(
                ActionReviewStatus.REJECTED,
                "Az ALL-is-One nem készíthette elő a hangmintát.",
                decision_id=decision.id,
                reason=decision.reason,
            )
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "Javasolt macOS hangminta. Jóváhagyás után kizárólag a kiválasztott, helyben felismert hang saját mintamondata hallható.",
            decision_id=decision.id,
            action=proposal.action,
            capability=proposal.capability,
            parameters=proposal.parameters,
            reason=decision.reason,
        )

    def propose_readback(self, core: Core, *, text: str, voice_name: str | None = None, rate: int = 175, pitch: int = 50, volume: int = 80) -> ActionReviewResponse:
        """Prepare one exact fragment already visible in the local Web UI."""
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(authentication.status, authentication.human_message, reason=authentication.reason)
        try:
            decision = self._skill.propose_readback(
                core,
                MacOSTextReadbackRequest(text=text, voice_name=voice_name, rate=rate, pitch=pitch, volume=volume, authentication=authentication.authentication),
            )
        except ValueError as error:
            return self._failed(str(error))
        proposal = decision.action_proposal
        if proposal is None:
            return ActionReviewResponse(
                ActionReviewStatus.REJECTED,
                "Az ALL-is-One nem készíthette elő a kijelölt szöveg felolvasását.",
                decision_id=decision.id,
                reason=decision.reason,
            )
        return ActionReviewResponse(
            ActionReviewStatus.PROPOSED,
            "Javasolt helyi felolvasás. A jóváhagyás után csak ez az itt látható, kijelölt szöveg hangzik el; a szöveg nem kerül továbbításra.",
            decision_id=decision.id,
            action=proposal.action,
            capability=proposal.capability,
            parameters=proposal.parameters,
            reason=decision.reason,
        )

    def readback_with_persistent_local_approval(
        self, core: Core, *, text: str, voice_name: str | None = None, rate: int = 175, pitch: int = 50, volume: int = 80
    ) -> ActionReviewResponse:
        """Execute one readback under the user's enabled local UI preference.

        The preference is an explicit local-user choice.  Core still creates,
        issues and consumes a single-use action for each response, preserving
        the audit and exact-text boundary without asking again per message.
        """
        proposed = self.propose_readback(core, text=text, voice_name=voice_name, rate=rate, pitch=pitch, volume=volume)
        if proposed.status is not ActionReviewStatus.PROPOSED or proposed.decision_id is None:
            return proposed
        result = self.approve_and_execute(core, proposed.decision_id)
        if result.status is ActionReviewStatus.EXECUTED:
            return ActionReviewResponse(
                result.status,
                "A helyi, állandó felolvasási beállítás alapján az AI-válasz felolvasása elindult.",
                decision_id=result.decision_id,
                action=result.action,
                capability=result.capability,
                parameters=result.parameters,
            )
        return result

    def stop_readback(self) -> ActionReviewResponse:
        stopped = self._integration.stop()
        return ActionReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A helyi felolvasás leállt." if stopped else "Nincs aktív helyi felolvasás.",
            action="macos.speech.stop_readback",
            capability="speech_output",
        )

    def approve_and_execute(self, core: Core, decision_id: str) -> ActionReviewResponse:
        if not decision_id.strip():
            return self._failed("A jóváhagyáshoz hiányzik a műveleti javaslat azonosítója.")
        authentication = self._authentication(core)
        if authentication.authentication is None:
            return ActionReviewResponse(authentication.status, authentication.human_message, reason=authentication.reason)
        context = authentication.authentication
        issued = core.approve_action(
            decision_id,
            ExplicitActionApproval(decision_id, context.identity_id, "local_web_speech_review"),
        )
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        consumed, execution = self._skill.execute(core, issued.approved_action.id, self._integration)
        if consumed.approved_action is None or execution is None:
            return self._failed(consumed.reason)
        if execution.status is ActionExecutionStatus.SUCCESS:
            return ActionReviewResponse(
                ActionReviewStatus.EXECUTED,
                "A jóváhagyott macOS hangminta lejátszása elindult.",
                decision_id=decision_id,
                action=execution.action,
                capability=execution.capability,
                parameters=execution.parameters,
            )
        return ActionReviewResponse(
            ActionReviewStatus.FAILED,
            "A jóváhagyott macOS hangminta nem játszható le.",
            decision_id=decision_id,
            action=execution.action,
            capability=execution.capability,
            parameters=execution.parameters,
            reason=execution.reason,
        )

    @staticmethod
    def _authentication(core: Core) -> _OwnerContext:
        service = core.local_platform_authentication
        if service is None:
            return _OwnerContext(
                ActionReviewStatus.UNAVAILABLE,
                "A helyi platformos tulajdonosi kontextus nem elérhető.",
                "local_platform_authentication_not_configured",
            )
        snapshot = service.inspect()
        if snapshot.authentication is None:
            return _OwnerContext(
                ActionReviewStatus.REJECTED,
                "A hangmintához a helyi tulajdonosi munkamenetnek aktívnak kell lennie.",
                snapshot.reason,
            )
        return _OwnerContext(
            ActionReviewStatus.PROPOSED,
            "A helyi tulajdonosi kontextus aktív; a hangminta külön jóváhagyást igényel.",
            authentication=snapshot.authentication,
        )

    @staticmethod
    def _failed(reason: str | None) -> ActionReviewResponse:
        return ActionReviewResponse(
            ActionReviewStatus.FAILED,
            "A macOS hangminta nem készíthető elő.",
            reason=reason,
        )
