"""Core-routed, explicit text clipboard read from one metadata snapshot."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.clipboard_read_integration import ClipboardReadResult, MacOSClipboardReadIntegration
from Platform.clipboard import ClipboardMetadataSnapshot


@dataclass(frozen=True, slots=True)
class MacOSClipboardReadRequest:
    snapshot: ClipboardMetadataSnapshot
    authentication: AuthenticationContext
    maximum_bytes: int = 16_384
    source: str = "interaction"


class MacOSClipboardSkill:
    def propose_read_text(self, core: Core, request: MacOSClipboardReadRequest) -> CoreDecision:
        if "text" not in request.snapshot.categories:
            raise ValueError("The current clipboard metadata does not declare plain text.")
        if not 0 < request.maximum_bytes <= MacOSClipboardReadIntegration.MAXIMUM_BYTES:
            raise ValueError("Clipboard text reads require a bounded maximum byte count.")
        return core.propose_operation(
            OperationRequest(
                "macos.clipboard.read_text", request.source,
                {
                    "expected_change_count": str(request.snapshot.change_count),
                    "maximum_bytes": str(request.maximum_bytes),
                },
                request.authentication,
            )
        )

    @staticmethod
    def execute_read_text(
        core: Core, action_id: str, integration: MacOSClipboardReadIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None, ClipboardReadResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None, None
        execution, payload = integration.execute(consumable.approved_action)
        core.record_action_execution(execution)
        return consumable, execution, payload
