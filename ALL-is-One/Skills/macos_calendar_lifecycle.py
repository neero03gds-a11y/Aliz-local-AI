"""Core-routed, version-bound macOS calendar update and delete flows."""

from __future__ import annotations

import json
from collections.abc import Mapping

from Core.action_authorization import ActionAuthorizationResult
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.decision import CoreDecision
from Core.Identity.identity import AuthenticationContext
from Core.operation_contract import OperationRequest
from Integrations.macOS.calendar_create_integration import MacOSCalendarCreateIntegration
from Integrations.macOS.calendar_lifecycle_integration import (
    CalendarLifecycleResult,
    MacOSCalendarLifecycleIntegration,
)


class MacOSCalendarLifecycleSkill:
    """Prepare exact event lifecycle operations without storing event content."""

    AUTHORIZED_STATES = frozenset({"authorized", "full_access"})

    def propose_update(
        self,
        core: Core,
        *,
        event_id: str,
        expected_last_modified: str,
        event: Mapping[str, object],
        authorization_status: str,
        authentication: AuthenticationContext,
        source: str = "interaction",
    ) -> CoreDecision:
        self._validate_target(event_id, expected_last_modified, authorization_status)
        normalized = MacOSCalendarCreateIntegration.validate_event(event)
        target = f"calendar:update_event:{event_id}:{expected_last_modified}"
        payload = core.stage_calendar_event_payload(
            owner_id=authentication.identity_id, event=normalized, target=target
        )
        return core.propose_operation(
            OperationRequest(
                MacOSCalendarLifecycleIntegration.UPDATE_ACTION,
                source,
                {
                    "event_id": event_id,
                    "expected_last_modified": expected_last_modified,
                    "payload_id": payload.id,
                    "payload_sha256": payload.sha256,
                    "payload_bytes": str(payload.byte_count),
                    "expected_authorization_status": authorization_status,
                },
                authentication,
            )
        )

    def propose_delete(
        self,
        core: Core,
        *,
        event_id: str,
        expected_last_modified: str,
        authorization_status: str,
        authentication: AuthenticationContext,
        source: str = "interaction",
    ) -> CoreDecision:
        self._validate_target(event_id, expected_last_modified, authorization_status)
        return core.propose_operation(
            OperationRequest(
                MacOSCalendarLifecycleIntegration.DELETE_ACTION,
                source,
                {
                    "event_id": event_id,
                    "expected_last_modified": expected_last_modified,
                    "expected_authorization_status": authorization_status,
                },
                authentication,
            )
        )

    @staticmethod
    def execute_update(
        core: Core,
        action_id: str,
        integration: MacOSCalendarLifecycleIntegration,
    ) -> tuple[
        ActionAuthorizationResult,
        ActionExecutionResult | None,
        CalendarLifecycleResult | None,
    ]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None, None
        try:
            event = core.consume_calendar_event_payload(consumable.approved_action)
        except (ValueError, json.JSONDecodeError) as error:
            execution = ActionExecutionResult(
                consumable.approved_action.id,
                consumable.approved_action.action,
                consumable.approved_action.capability,
                consumable.approved_action.parameters,
                ActionExecutionStatus.NOT_EXECUTABLE,
                str(error),
            )
            core.record_action_execution(execution)
            return consumable, execution, None
        execution, result = integration.execute_update(
            consumable.approved_action, event=event
        )
        core.record_action_execution(execution)
        return consumable, execution, result

    @staticmethod
    def execute_delete(
        core: Core,
        action_id: str,
        integration: MacOSCalendarLifecycleIntegration,
    ) -> tuple[
        ActionAuthorizationResult,
        ActionExecutionResult | None,
        CalendarLifecycleResult | None,
    ]:
        consumable = core.consume_approved_action(action_id)
        if consumable.approved_action is None:
            return consumable, None, None
        execution, result = integration.execute_delete(consumable.approved_action)
        core.record_action_execution(execution)
        return consumable, execution, result

    @classmethod
    def _validate_target(
        cls, event_id: str, expected_last_modified: str, authorization_status: str
    ) -> None:
        if not event_id.strip() or not expected_last_modified.strip():
            raise ValueError(
                "Calendar lifecycle operations require exact event and version evidence."
            )
        if authorization_status not in cls.AUTHORIZED_STATES:
            raise ValueError(
                "Calendar lifecycle operations require an already-authorized full read/write snapshot."
            )
