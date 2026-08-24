"""Core-routed Linux clipboard write with one-use payload."""

from __future__ import annotations

from datetime import datetime, timezone

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.linux.clipboard_write_integration import LinuxClipboardWriteIntegration
from Platform.clipboard import ClipboardMetadataSnapshot
from Platform.Linux.clipboard_discovery import LinuxClipboardDiscovery


class LinuxClipboardSkill:
    MAXIMUM_EVIDENCE_AGE_SECONDS = 10.0

    def propose_write_text(self, core: Core, *, snapshot: ClipboardMetadataSnapshot, authentication: AuthenticationContext, text: str, source: str = "interaction") -> CoreDecision:
        age = (datetime.now(timezone.utc) - snapshot.observed_at).total_seconds()
        if snapshot.platform_id != "linux" or snapshot.reads_content or snapshot.source != LinuxClipboardDiscovery.SOURCE or not source.strip():
            raise ValueError("Linux clipboard writes require content-free Linux metadata and an explicit source.")
        if not 0 <= age <= self.MAXIMUM_EVIDENCE_AGE_SECONDS:
            raise ValueError("The Linux clipboard evidence is stale.")
        payload = core.stage_clipboard_write_payload(expected_change_count=snapshot.change_count, owner_id=authentication.identity_id, text=text)
        return core.propose_operation(OperationRequest(
            "linux.clipboard.write_text", source,
            {"expected_change_count": str(snapshot.change_count), "payload_id": payload.id, "payload_sha256": payload.sha256, "payload_bytes": str(payload.byte_count)},
            authentication,
        ))

    @staticmethod
    def execute_write_text(core: Core, action_id: str, integration: LinuxClipboardWriteIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        try: text = core.consume_clipboard_write_payload(consumable.approved_action)
        except ValueError as error:
            result = ActionExecutionResult(consumable.approved_action.id, consumable.approved_action.action, consumable.approved_action.capability, consumable.approved_action.parameters, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
            core.record_action_execution(result); return consumable, result
        result = integration.execute(consumable.approved_action, text=text)
        core.record_action_execution(result)
        return consumable, result
