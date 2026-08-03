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
    SET_BOUNDS = "macos.window.set_bounds"
    ENTER_FULLSCREEN = "macos.window.enter_fullscreen"
    EXIT_FULLSCREEN = "macos.window.exit_fullscreen"


@dataclass(frozen=True, slots=True)
class MacOSWindowRequest:
    action: MacOSWindowAction
    snapshot: ForegroundApplicationSnapshot
    target_bounds: tuple[float, float, float, float] | None = None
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
        if request.action is MacOSWindowAction.SET_BOUNDS:
            if request.target_bounds is None:
                raise ValueError("Window movement and resizing require an exact target rectangle.")
            target_x, target_y, target_width, target_height = request.target_bounds
            if target_width <= 0 or target_height <= 0:
                raise ValueError("Target window dimensions must be positive.")
            parameters.update(
                {
                    "target_x": str(target_x),
                    "target_y": str(target_y),
                    "target_width": str(target_width),
                    "target_height": str(target_height),
                }
            )
        elif request.target_bounds is not None:
            raise ValueError("Only set-bounds may carry a target rectangle.")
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
