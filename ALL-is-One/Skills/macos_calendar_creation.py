"""Core-routed proposal and execution for one macOS calendar event."""

from __future__ import annotations

import json
from collections.abc import Mapping

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.calendar_create_integration import CalendarCreateResult, MacOSCalendarCreateIntegration


class MacOSCalendarCreationSkill:
    def propose(self, core: Core, *, event: Mapping[str, object], authorization_status: str, authentication: AuthenticationContext, source: str = "interaction") -> CoreDecision:
        normalized = MacOSCalendarCreateIntegration.validate_event(event)
        if authorization_status not in {"authorized", "full_access", "write_only"}:
            raise ValueError("Calendar creation requires an already-authorized native capability snapshot.")
        payload = core.stage_calendar_event_payload(owner_id=authentication.identity_id, event=normalized)
        return core.propose_operation(OperationRequest(
            "macos.calendar.create_event", source,
            {
                "payload_id": payload.id, "payload_sha256": payload.sha256,
                "payload_bytes": str(payload.byte_count),
                "expected_authorization_status": authorization_status,
            }, authentication,
        ))

    @staticmethod
    def execute(core: Core, action_id: str, integration: MacOSCalendarCreateIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None, CalendarCreateResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None, None
        try:
            event = core.consume_calendar_event_payload(consumable.approved_action)
        except (ValueError, json.JSONDecodeError) as error:
            result = ActionExecutionResult(
                consumable.approved_action.id, consumable.approved_action.action,
                consumable.approved_action.capability, consumable.approved_action.parameters,
                ActionExecutionStatus.NOT_EXECUTABLE, str(error),
            )
            core.record_action_execution(result)
            return consumable, result, None
        execution, created = integration.execute(consumable.approved_action, event=event)
        core.record_action_execution(execution)
        return consumable, execution, created
