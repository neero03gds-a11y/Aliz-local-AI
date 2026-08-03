"""Core-routed normal quit for one exactly discovered macOS application."""

from __future__ import annotations

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.application_lifecycle_integration import MacOSApplicationLifecycleIntegration
from Platform.foreground import ForegroundApplicationSnapshot


class MacOSApplicationLifecycleSkill:
    def propose_quit(
        self,
        core: Core,
        snapshot: ForegroundApplicationSnapshot,
        authentication: AuthenticationContext,
        *,
        source: str = "interaction",
    ) -> CoreDecision:
        if not snapshot.bundle_identifier:
            raise ValueError("Application quit requires a discovered bundle identifier.")
        return core.propose_operation(
            OperationRequest(
                "macos.application.quit",
                source,
                {"owner_pid": str(snapshot.pid), "bundle_identifier": snapshot.bundle_identifier},
                authentication,
            )
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: MacOSApplicationLifecycleIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result
