"""Token-gateway-ready review for one explicit macOS dictation draft."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.dictation_draft import DictationDraftService
from Integrations.macOS.speech_transcription_integration import MacOSSpeechTranscriptionIntegration
from Interaction.action_review import ActionReviewStatus, MacOSActionReviewService
from Skills.macos_speech_transcription import (
    MacOSSpeechTranscriptionRequest,
    MacOSSpeechTranscriptionSkill,
)


@dataclass(frozen=True, slots=True)
class DictationReviewResponse:
    status: ActionReviewStatus
    human_message: str
    decision_id: str | None = None
    draft: Mapping[str, object] | None = None
    reason: str | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "status": self.status.value,
            "human_message": self.human_message,
            "decision_id": self.decision_id,
            "draft": dict(self.draft) if self.draft is not None else None,
            "reason": self.reason,
        }


class MacOSDictationReviewService:
    """Create one editable, unsent draft from one approved voice turn."""

    def __init__(
        self,
        *,
        skill: MacOSSpeechTranscriptionSkill | None = None,
        integration: MacOSSpeechTranscriptionIntegration | None = None,
        drafts: DictationDraftService | None = None,
    ) -> None:
        self._skill = skill or MacOSSpeechTranscriptionSkill()
        self._integration = integration or MacOSSpeechTranscriptionIntegration()
        self._drafts = drafts or DictationDraftService()
        self._handled_decision_ids: set[str] = set()

    def catalog(self, core: Core) -> dict[str, object]:
        capability = core.runtime.capabilities.get("speech_input")
        details: Mapping[str, object] = capability.details if capability is not None else {}
        owner = MacOSActionReviewService._authentication(core)
        return {
            "status": details.get("status", "unavailable"),
            "preferred_locale": details.get("preferred_locale", "hu_HU"),
            "supported_locales": tuple(details.get("supported_locales", ())),
            "owner_context": owner.as_dict(),
            "policy_level": "medium",
            "automatic_send": False,
            "persistent_transcript": False,
        }

    def propose(self, core: Core, *, locale: str) -> DictationReviewResponse:
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return DictationReviewResponse(
                owner.status, owner.human_message, reason=owner.reason
            )
        try:
            decision = self._skill.propose(
                core,
                MacOSSpeechTranscriptionRequest(locale, owner.authentication),
            )
        except ValueError as error:
            return self._failed(str(error))
        proposal = decision.action_proposal
        if proposal is None:
            return DictationReviewResponse(
                ActionReviewStatus.REJECTED,
                "A diktálás nem készíthető elő.",
                decision_id=decision.id,
                reason=decision.reason,
            )
        return DictationReviewResponse(
            ActionReviewStatus.PROPOSED,
            "Egy egyszeri diktálás indítható. Az átirat szerkeszthető piszkozat lesz, és nem küldődik el automatikusan.",
            decision_id=decision.id,
        )

    def approve_and_transcribe(
        self, core: Core, decision_id: str
    ) -> DictationReviewResponse:
        if not decision_id.strip():
            return self._failed("A diktálási javaslat azonosítója hiányzik.")
        if decision_id in self._handled_decision_ids:
            return self._failed("Ezt a diktálási javaslatot már feldolgoztuk.")
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return DictationReviewResponse(
                owner.status, owner.human_message, reason=owner.reason
            )
        issued = core.approve_action(
            decision_id,
            ExplicitActionApproval(
                decision_id,
                owner.authentication.identity_id,
                "dashboard_alpha_dictation_review",
            ),
        )
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        self._handled_decision_ids.add(decision_id)
        consumed, execution, transcript = self._skill.execute(
            core, issued.approved_action.id, self._integration
        )
        if consumed.approved_action is None or execution is None or transcript is None:
            return self._failed(consumed.reason)
        if execution.status is not ActionExecutionStatus.SUCCESS or not transcript.transcript:
            return self._failed(transcript.reason or execution.reason)
        draft = self._drafts.create(transcript.transcript)
        return DictationReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A diktálás elkészült. Ellenőrizd és szerkeszd az átiratot küldés előtt.",
            decision_id=decision_id,
            draft={
                "schema": "dictation_draft.v1",
                "draft_id": draft.draft_id,
                "text": draft.text,
                "created_at": draft.created_at.isoformat(),
                "source": draft.source,
                "sent": False,
            },
        )

    @staticmethod
    def _failed(reason: str | None) -> DictationReviewResponse:
        return DictationReviewResponse(
            ActionReviewStatus.FAILED,
            "A diktálás nem sikerült; üzenet nem lett elküldve.",
            reason=reason,
        )
