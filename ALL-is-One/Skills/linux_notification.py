"""Core-routed one-shot Linux desktop notification."""

from __future__ import annotations

from datetime import datetime, timezone

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.linux.notification_integration import LinuxNotificationIntegration
from Platform.notification import NotificationCapabilitySnapshot
from Platform.Linux.notification_discovery import LinuxNotificationDiscovery


class LinuxNotificationSkill:
    MAXIMUM_READINESS_AGE_SECONDS = 10.0

    def propose(self, core: Core, *, capability: NotificationCapabilitySnapshot, authentication: AuthenticationContext, title: str, body: str, source: str = "interaction") -> CoreDecision:
        age = (datetime.now(timezone.utc) - capability.observed_at).total_seconds()
        if capability.platform_id != "linux" or capability.source != LinuxNotificationDiscovery.SOURCE or capability.prompt_started or not capability.can_deliver or not source.strip():
            raise ValueError("Linux notification delivery requires truthful native readiness and an explicit source.")
        if not 0 <= age <= self.MAXIMUM_READINESS_AGE_SECONDS:
            raise ValueError("The Linux notification readiness evidence is stale.")
        payload = core.stage_notification_payload(owner_id=authentication.identity_id, title=title, body=body)
        return core.propose_operation(OperationRequest(
            "linux.notification.deliver", source,
            {"payload_id": payload.id, "payload_sha256": payload.sha256, "payload_bytes": str(payload.byte_count)}, authentication,
        ))

    @staticmethod
    def execute(core: Core, action_id: str, integration: LinuxNotificationIntegration) -> tuple[ActionAuthorizationResult, ActionExecutionResult | None]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None
        try: title, body = core.consume_notification_payload(consumable.approved_action)
        except ValueError as error:
            result = ActionExecutionResult(consumable.approved_action.id, consumable.approved_action.action, consumable.approved_action.capability, consumable.approved_action.parameters, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
            core.record_action_execution(result); return consumable, result
        result = integration.execute(consumable.approved_action, title=title, body=body)
        core.record_action_execution(result)
        return consumable, result
