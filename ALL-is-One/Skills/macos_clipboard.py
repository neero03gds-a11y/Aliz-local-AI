"""Core-routed, explicit text clipboard read from one metadata snapshot."""

from __future__ import annotations

from dataclasses import dataclass

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.clipboard_read_integration import ClipboardReadResult, MacOSClipboardReadIntegration
from Integrations.macOS.clipboard_write_integration import MacOSClipboardWriteIntegration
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

    def propose_write_text(
        self,
        core: Core,
        *,
        snapshot: ClipboardMetadataSnapshot,
        authentication: AuthenticationContext,
        text: str,
        source: str = "interaction",
    ) -> CoreDecision:
        if not source.strip():
            raise ValueError("Clipboard writes require an explicit source.")
        payload = core.stage_clipboard_write_payload(
            expected_change_count=snapshot.change_count,
            owner_id=authentication.identity_id,
            text=text,
        )
        return core.propose_operation(
            OperationRequest(
                "macos.clipboard.write_text",
                source,
                {
                    "expected_change_count": str(snapshot.change_count),
                    "payload_id": payload.id,
                    "payload_sha256": payload.sha256,
                    "payload_bytes": str(payload.byte_count),
                },
                authentication,
            )
        )

    @staticmethod
    def execute_write_text(
        core: Core,
        action_id: str,
        integration: MacOSClipboardWriteIntegration,
    ) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        try:
            text = core.consume_clipboard_write_payload(consumable.approved_action)
        except ValueError as error:
            result = ActionExecutionResult(
                consumable.approved_action.id,
                consumable.approved_action.action,
                consumable.approved_action.capability,
                consumable.approved_action.parameters,
                ActionExecutionStatus.NOT_EXECUTABLE,
                str(error),
            )
            core.record_action_execution(result)
            return consumable, result
        result = integration.execute(consumable.approved_action, text=text)
        core.record_action_execution(result)
        return consumable, result
