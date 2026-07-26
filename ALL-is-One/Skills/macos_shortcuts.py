"""Core-governed macOS Shortcut request mapping."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.shortcuts_integration import MacOSShortcutsIntegration


@dataclass(frozen=True, slots=True)
class MacOSShortcutRequest:
    """One exact Shortcut name already selected from Platform facts."""

    shortcut_name: str
    source: str = "interaction"


class MacOSShortcutsSkill:
    """Propose and execute exactly one known Shortcut through the Core."""

    ACTION = "macos.shortcuts.run"

    def propose(
        self,
        core: Core,
        request: MacOSShortcutRequest,
        authentication: AuthenticationContext,
    ) -> CoreDecision:
        if not request.source.strip():
            raise ValueError("Shortcut requests require an explicit source.")
        name = request.shortcut_name.strip()
        if not name:
            raise ValueError("Shortcut execution requires an exact Shortcut name.")
        if name not in core.describe_shortcuts():
            raise ValueError("The Shortcut is not present in Platform Discovery's current catalog.")
        return core.propose_operation(
            OperationRequest(
                self.ACTION,
                source=request.source,
                parameters={"shortcut_name": name},
                authentication=authentication,
            )
        )

    def execute(
        self,
        core: Core,
        action_id: str,
        integration: MacOSShortcutsIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        """Consume one Core approval before the fixed native call can occur."""
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        result = integration.execute(consumable.approved_action)
        core.record_action_execution(result)
        return consumable, result
