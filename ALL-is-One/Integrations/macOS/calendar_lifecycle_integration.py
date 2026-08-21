"""Version-bound macOS calendar update and delete operations.

The Integration receives only an already approved action.  It rechecks the
native authorization state and the EventKit ``lastModifiedDate`` immediately
before changing one exact event.  It never opens a consent prompt.
"""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Integrations.macOS.calendar_create_integration import MacOSCalendarCreateIntegration


@dataclass(frozen=True, slots=True)
class CalendarLifecycleResult:
    event_id: str | None = None
    last_modified: str | None = None
    reason: str | None = None


class MacOSCalendarLifecycleIntegration:
    """Apply one exact EventKit lifecycle mutation without target drift."""

    UPDATE_ACTION = "macos.calendar.update_event"
    DELETE_ACTION = "macos.calendar.delete_event"
    CAPABILITY = "calendar"
    AUTHORIZED_STATES = frozenset({"authorized", "full_access"})

    def __init__(
        self,
        *,
        attempt_update: Callable[
            [Mapping[str, object], str, str, str], CalendarLifecycleResult
        ]
        | None = None,
        attempt_delete: Callable[[str, str, str], CalendarLifecycleResult] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._attempt_update = attempt_update or self._update_event
        self._attempt_delete = attempt_delete or self._delete_event
        self._platform_name = platform_name or platform.system()

    def execute_update(
        self,
        approved_action: ApprovedAction,
        *,
        event: Mapping[str, object],
    ) -> tuple[ActionExecutionResult, CalendarLifecycleResult]:
        evidence = self._validated_evidence(approved_action, self.UPDATE_ACTION)
        if isinstance(evidence, str):
            return self._failure(approved_action, evidence, not_executable=True)
        try:
            normalized = MacOSCalendarCreateIntegration.validate_event(event)
        except ValueError as error:
            return self._failure(approved_action, str(error), not_executable=True)
        event_id, last_modified, expected_status = evidence
        result = self._attempt_update(
            normalized, event_id, last_modified, expected_status
        )
        if result.reason is not None or result.event_id != event_id or not result.last_modified:
            return self._failure(
                approved_action, result.reason or "calendar_update_result_mismatch"
            )
        return self._execution(approved_action, ActionExecutionStatus.SUCCESS), result

    def execute_delete(
        self, approved_action: ApprovedAction
    ) -> tuple[ActionExecutionResult, CalendarLifecycleResult]:
        evidence = self._validated_evidence(approved_action, self.DELETE_ACTION)
        if isinstance(evidence, str):
            return self._failure(approved_action, evidence, not_executable=True)
        event_id, last_modified, expected_status = evidence
        result = self._attempt_delete(event_id, last_modified, expected_status)
        if result.reason is not None or result.event_id != event_id:
            return self._failure(
                approved_action, result.reason or "calendar_delete_result_mismatch"
            )
        return self._execution(approved_action, ActionExecutionStatus.SUCCESS), result

    def _validated_evidence(
        self, approved_action: ApprovedAction, expected_action: str
    ) -> tuple[str, str, str] | str:
        if self._platform_name != "Darwin":
            return "macos_required"
        if (
            approved_action.action != expected_action
            or approved_action.capability != self.CAPABILITY
        ):
            return "unsupported_approved_action"
        event_id = approved_action.parameters.get("event_id", "")
        last_modified = approved_action.parameters.get("expected_last_modified", "")
        expected_status = approved_action.parameters.get(
            "expected_authorization_status", ""
        )
        if (
            not event_id.strip()
            or not last_modified.strip()
            or expected_status not in self.AUTHORIZED_STATES
        ):
            return "invalid_calendar_lifecycle_contract"
        return event_id, last_modified, expected_status

    @staticmethod
    def _run_native(
        operation: str,
        event_id: str,
        expected_last_modified: str,
        expected_status: str,
        event: Mapping[str, object] | None = None,
    ) -> CalendarLifecycleResult:
        swift = shutil.which("swift")
        if swift is None:
            return CalendarLifecycleResult(reason="swift_unavailable")
        try:
            completed = subprocess.run(
                (
                    swift,
                    str(Path(__file__).with_suffix(".swift")),
                    operation,
                    expected_status,
                    event_id,
                    expected_last_modified,
                ),
                input=(
                    json.dumps(dict(event), ensure_ascii=False)
                    if event is not None
                    else ""
                ),
                capture_output=True,
                text=True,
                check=False,
                timeout=20,
            )
            message = json.loads(completed.stdout)
        except (OSError, TypeError, ValueError, subprocess.SubprocessError):
            return CalendarLifecycleResult(reason="native_calendar_lifecycle_unavailable")
        if message.get("status") != "success" or message.get("prompt_started") is not False:
            return CalendarLifecycleResult(
                reason=str(message.get("reason") or "calendar_lifecycle_failed")
            )
        returned_event_id = message.get("event_id")
        if not isinstance(returned_event_id, str) or not returned_event_id:
            return CalendarLifecycleResult(reason="calendar_lifecycle_result_mismatch")
        last_modified = message.get("last_modified")
        return CalendarLifecycleResult(
            returned_event_id,
            last_modified if isinstance(last_modified, str) and last_modified else None,
        )

    @classmethod
    def _update_event(
        cls,
        event: Mapping[str, object],
        event_id: str,
        expected_last_modified: str,
        expected_status: str,
    ) -> CalendarLifecycleResult:
        return cls._run_native(
            "update", event_id, expected_last_modified, expected_status, event
        )

    @classmethod
    def _delete_event(
        cls, event_id: str, expected_last_modified: str, expected_status: str
    ) -> CalendarLifecycleResult:
        return cls._run_native(
            "delete", event_id, expected_last_modified, expected_status
        )

    def _failure(
        self,
        action: ApprovedAction,
        reason: str,
        *,
        not_executable: bool = False,
    ) -> tuple[ActionExecutionResult, CalendarLifecycleResult]:
        status = (
            ActionExecutionStatus.NOT_EXECUTABLE
            if not_executable
            else ActionExecutionStatus.FAILED
        )
        return self._execution(action, status, reason), CalendarLifecycleResult(
            reason=reason
        )

    @staticmethod
    def _execution(
        action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id,
            action.action,
            action.capability,
            action.parameters,
            status,
            reason,
        )
