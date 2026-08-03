"""Core-routed bounded macOS calendar reads."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.calendar_read_integration import CalendarReadResult, MacOSCalendarReadIntegration


@dataclass(frozen=True, slots=True)
class MacOSCalendarReadRequest:
    start_at: datetime
    end_at: datetime
    maximum_results: int
    authorization_status: str
    authentication: AuthenticationContext
    source: str = "interaction"


class MacOSCalendarSkill:
    def propose_read(self, core: Core, request: MacOSCalendarReadRequest) -> CoreDecision:
        if request.start_at.tzinfo is None or request.end_at.tzinfo is None:
            raise ValueError("Calendar reads require timezone-aware bounds.")
        if request.end_at <= request.start_at or request.end_at - request.start_at > MacOSCalendarReadIntegration.MAXIMUM_WINDOW:
            raise ValueError("Calendar read window must be positive and at most 31 days.")
        if not 0 < request.maximum_results <= MacOSCalendarReadIntegration.MAXIMUM_RESULTS:
            raise ValueError("Calendar read result count must be between 1 and 100.")
        if request.authorization_status not in {"authorized", "full_access"}:
            raise ValueError("Calendar read requires an already-authorized native capability snapshot.")
        return core.propose_operation(OperationRequest(
            "macos.calendar.read_events", request.source,
            {
                "start_at": request.start_at.isoformat(), "end_at": request.end_at.isoformat(),
                "maximum_results": str(request.maximum_results),
                "expected_authorization_status": request.authorization_status,
            }, request.authentication,
        ))

    @staticmethod
    def execute(core: Core, action_id: str, integration: MacOSCalendarReadIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None, CalendarReadResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None, None
        execution, payload = integration.execute(consumable.approved_action)
        core.record_action_execution(execution)
        return consumable, execution, payload
