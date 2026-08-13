"""Core-routed Linux X11 window operations bound to fresh evidence."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.linux.window_management_integration import LinuxWindowManagementIntegration
from Platform.foreground import ForegroundApplicationSnapshot


class LinuxWindowAction(StrEnum):
    MINIMIZE = "linux.window.minimize"


@dataclass(frozen=True, slots=True)
class LinuxWindowRequest:
    action: LinuxWindowAction
    snapshot: ForegroundApplicationSnapshot
    source: str = "interaction"


class LinuxWindowManagementSkill:
    MAXIMUM_EVIDENCE_AGE_SECONDS = 5.0

    def propose(self, core: Core, request: LinuxWindowRequest, authentication: AuthenticationContext) -> CoreDecision:
        snapshot = request.snapshot
        window = snapshot.frontmost_window
        if snapshot.platform_id != "linux" or snapshot.source != "linux.X11.EWMH._NET_ACTIVE_WINDOW" or snapshot.reads_window_content or window is None or not window.onscreen:
            raise ValueError("Linux window management requires one X11 foreground snapshot.")
        if window.owner_pid != snapshot.pid:
            raise ValueError("The foreground window owner does not match its application.")
        age = (datetime.now(timezone.utc) - snapshot.observed_at).total_seconds()
        if age < 0 or age > self.MAXIMUM_EVIDENCE_AGE_SECONDS:
            raise ValueError("The foreground window evidence is stale.")
        parameters = {
            "owner_pid": str(window.owner_pid), "window_id": str(window.window_id),
            "x": str(window.x), "y": str(window.y), "width": str(window.width), "height": str(window.height),
            "observed_at": snapshot.observed_at.isoformat(),
        }
        return core.propose_operation(OperationRequest(request.action.value, request.source, parameters, authentication))

    @staticmethod
    def execute(core: Core, action_id: str, integration: LinuxWindowManagementIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result
