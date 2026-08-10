"""Human-visible review for bounded macOS clipboard and calendar operations."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus
from Integrations.macOS.calendar_create_integration import MacOSCalendarCreateIntegration
from Integrations.macOS.calendar_read_integration import MacOSCalendarReadIntegration
from Integrations.macOS.clipboard_read_integration import MacOSClipboardReadIntegration
from Integrations.macOS.clipboard_write_integration import MacOSClipboardWriteIntegration
from Interaction.action_review import ActionReviewStatus, MacOSActionReviewService
from Skills.macos_calendar import MacOSCalendarReadRequest, MacOSCalendarSkill
from Skills.macos_calendar_creation import MacOSCalendarCreationSkill
from Skills.macos_clipboard import MacOSClipboardReadRequest, MacOSClipboardSkill


@dataclass(frozen=True, slots=True)
class MacOSProductivityReviewResponse:
    status: ActionReviewStatus
    human_message: str
    decision_id: str | None = None
    action: str | None = None
    parameters: Mapping[str, object] | None = None
    result: object | None = None
    reason: str | None = None

    def as_dict(self) -> dict[str, object]:
        return {
            "status": self.status.value,
            "human_message": self.human_message,
            "decision_id": self.decision_id,
            "action": self.action,
            "parameters": dict(self.parameters or {}),
            "result": self.result,
            "reason": self.reason,
        }


class MacOSProductivityReviewService:
    """Expose payload-minimised clipboard and calendar operations through Core."""

    _LABELS = {
        "macos.clipboard.read_text": "A vágólap szövegének egyszeri olvasása",
        "macos.clipboard.write_text": "Szöveg másolása a vágólapra",
        "macos.calendar.read_events": "Naptáresemények egyszeri lekérdezése",
        "macos.calendar.create_event": "Naptáresemény létrehozása",
    }

    def __init__(
        self,
        *,
        clipboard_skill: MacOSClipboardSkill | None = None,
        clipboard_read: MacOSClipboardReadIntegration | None = None,
        clipboard_write: MacOSClipboardWriteIntegration | None = None,
        calendar_skill: MacOSCalendarSkill | None = None,
        calendar_read: MacOSCalendarReadIntegration | None = None,
        calendar_creation_skill: MacOSCalendarCreationSkill | None = None,
        calendar_create: MacOSCalendarCreateIntegration | None = None,
    ) -> None:
        self._clipboard_skill = clipboard_skill or MacOSClipboardSkill()
        self._clipboard_read = clipboard_read or MacOSClipboardReadIntegration()
        self._clipboard_write = clipboard_write or MacOSClipboardWriteIntegration()
        self._calendar_skill = calendar_skill or MacOSCalendarSkill()
        self._calendar_read = calendar_read or MacOSCalendarReadIntegration()
        self._calendar_creation_skill = calendar_creation_skill or MacOSCalendarCreationSkill()
        self._calendar_create = calendar_create or MacOSCalendarCreateIntegration()

    def catalog(self, core: Core) -> dict[str, object]:
        authentication = MacOSActionReviewService._authentication(core)
        return {
            "actions": tuple({"id": key, "label": value} for key, value in self._LABELS.items()),
            "owner_context": authentication.as_dict(),
            "payload_persistence": "ephemeral_only",
        }

    def propose(
        self,
        core: Core,
        *,
        action: str,
        text: str | None = None,
        start_at: str | None = None,
        end_at: str | None = None,
        maximum_results: int = 25,
        event: Mapping[str, object] | None = None,
    ) -> MacOSProductivityReviewResponse:
        if action not in self._LABELS:
            return self._failed("Ez a produktivitási művelet nem támogatott.")
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return MacOSProductivityReviewResponse(
                owner.status, owner.human_message, reason=owner.reason
            )
        try:
            platform = core.runtime.engine_runtime.platform
            if action.startswith("macos.clipboard."):
                snapshot = platform.read_clipboard_metadata()
                if action.endswith("read_text"):
                    if text is not None:
                        raise ValueError("A vágólap olvasása nem fogad szöveges payloadot.")
                    decision = self._clipboard_skill.propose_read_text(
                        core,
                        MacOSClipboardReadRequest(
                            snapshot, owner.authentication, source="dashboard_productivity_review"
                        ),
                    )
                else:
                    if text is None:
                        raise ValueError("A vágólapíráshoz explicit szöveg szükséges.")
                    decision = self._clipboard_skill.propose_write_text(
                        core,
                        snapshot=snapshot,
                        authentication=owner.authentication,
                        text=text,
                        source="dashboard_productivity_review",
                    )
            else:
                capability = core.runtime.capabilities.get("calendar")
                authorization = (
                    str(capability.details.get("authorization_status", ""))
                    if capability is not None
                    else ""
                )
                if action.endswith("read_events"):
                    if start_at is None or end_at is None:
                        raise ValueError("A naptárolvasáshoz kezdő- és végidő szükséges.")
                    decision = self._calendar_skill.propose_read(
                        core,
                        MacOSCalendarReadRequest(
                            datetime.fromisoformat(start_at.replace("Z", "+00:00")),
                            datetime.fromisoformat(end_at.replace("Z", "+00:00")),
                            maximum_results,
                            authorization,
                            owner.authentication,
                            source="dashboard_productivity_review",
                        ),
                    )
                else:
                    if event is None:
                        raise ValueError("A naptáresemény létrehozásához pontos esemény szükséges.")
                    decision = self._calendar_creation_skill.propose(
                        core,
                        event=event,
                        authorization_status=authorization,
                        authentication=owner.authentication,
                        source="dashboard_productivity_review",
                    )
        except (KeyError, TypeError, ValueError) as error:
            return self._failed(str(error))
        proposal = decision.action_proposal
        if decision.status not in (DecisionStatus.PROPOSED, DecisionStatus.APPROVAL_REQUIRED) or proposal is None:
            return MacOSProductivityReviewResponse(
                ActionReviewStatus.REJECTED,
                "Az ALL-is-One nem javasolja ezt a műveletet.",
                decision_id=decision.id,
                reason=decision.reason,
            )
        return MacOSProductivityReviewResponse(
            ActionReviewStatus.PROPOSED,
            f"Javasolt művelet: {self._LABELS[action]}. Jóváhagyás nélkül nem történik semmi.",
            decision_id=decision.id,
            action=proposal.action,
            parameters=proposal.parameters,
            reason=decision.reason,
        )

    def approve_and_execute(self, core: Core, decision_id: str) -> MacOSProductivityReviewResponse:
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return MacOSProductivityReviewResponse(owner.status, owner.human_message, reason=owner.reason)
        issued = core.approve_action(
            decision_id,
            ExplicitActionApproval(
                decision_id, owner.authentication.identity_id, "dashboard_productivity_review"
            ),
        )
        if issued.status is not ActionAuthorizationStatus.ISSUED or issued.approved_action is None:
            return self._failed(issued.reason)
        approved = issued.approved_action
        result: object | None = None
        if approved.action == "macos.clipboard.read_text":
            consumed, execution, payload = self._clipboard_skill.execute_read_text(
                core, approved.id, self._clipboard_read
            )
            if payload is not None and payload.text is not None:
                result = {"text": payload.text, "byte_count": payload.byte_count}
        elif approved.action == "macos.clipboard.write_text":
            consumed, execution = self._clipboard_skill.execute_write_text(
                core, approved.id, self._clipboard_write
            )
        elif approved.action == "macos.calendar.read_events":
            consumed, execution, payload = self._calendar_skill.execute(
                core, approved.id, self._calendar_read
            )
            if payload is not None:
                result = {
                    "events": tuple({
                        "event_id": item.event_id,
                        "title": item.title,
                        "start_at": item.start_at.isoformat(),
                        "end_at": item.end_at.isoformat(),
                        "all_day": item.all_day,
                        "calendar_title": item.calendar_title,
                    } for item in payload.events)
                }
        else:
            consumed, execution, payload = self._calendar_creation_skill.execute(
                core, approved.id, self._calendar_create
            )
            if payload is not None and payload.event_id:
                result = {"event_id": payload.event_id}
        if consumed.approved_action is None or execution is None:
            return self._failed(consumed.reason)
        if execution.status is not ActionExecutionStatus.SUCCESS:
            return MacOSProductivityReviewResponse(
                ActionReviewStatus.FAILED,
                "A jóváhagyott macOS-művelet nem hajtható végre.",
                decision_id=decision_id,
                action=execution.action,
                parameters=execution.parameters,
                reason=execution.reason,
            )
        return MacOSProductivityReviewResponse(
            ActionReviewStatus.EXECUTED,
            "A jóváhagyott macOS-művelet sikeresen befejeződött.",
            decision_id=decision_id,
            action=execution.action,
            parameters=execution.parameters,
            result=result,
        )

    @staticmethod
    def _failed(reason: str | None) -> MacOSProductivityReviewResponse:
        return MacOSProductivityReviewResponse(
            ActionReviewStatus.FAILED,
            "A művelet nem készíthető elő.",
            reason=reason,
        )
