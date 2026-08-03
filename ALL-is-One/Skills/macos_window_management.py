"""Core-routed macOS window operations from one verified foreground snapshot."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.window_management_integration import MacOSWindowManagementIntegration
from Platform.foreground import ForegroundApplicationSnapshot


class MacOSWindowAction(StrEnum):
    MINIMIZE = "macos.window.minimize"
    RESTORE = "macos.window.restore"


@dataclass(frozen=True, slots=True)
class MacOSWindowRequest:
    action: MacOSWindowAction
    snapshot: ForegroundApplicationSnapshot
    source: str = "interaction"


class MacOSWindowManagementSkill:
    def propose(self, core: Core, request: MacOSWindowRequest, authentication: AuthenticationContext) -> CoreDecision:
        window = request.snapshot.frontmost_window
        if window is None:
            raise ValueError("Window management requires one visible foreground window snapshot.")
        if window.owner_pid != request.snapshot.pid:
            raise ValueError("The window owner must match the discovered foreground application.")
        parameters = {
            "owner_pid": str(window.owner_pid),
            "window_id": str(window.window_id),
            "x": str(window.x),
            "y": str(window.y),
            "width": str(window.width),
            "height": str(window.height),
        }
        return core.propose_operation(
            OperationRequest(request.action.value, request.source, parameters, authentication)
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: MacOSWindowManagementIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result
