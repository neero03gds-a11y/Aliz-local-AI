"""Create one approved macOS calendar event from an ephemeral payload."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


@dataclass(frozen=True, slots=True)
class CalendarCreateResult:
    event_id: str | None = None
    reason: str | None = None


class MacOSCalendarCreateIntegration:
    ACTION = "macos.calendar.create_event"
    CAPABILITY = "calendar"
    MAXIMUM_DURATION = timedelta(days=7)

    def __init__(self, *, attempt: Callable[[Mapping[str, object], str], CalendarCreateResult] | None = None, platform_name: str | None = None) -> None:
        self._attempt = attempt or self._create_event
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction, *, event: Mapping[str, object]) -> tuple[ActionExecutionResult, CalendarCreateResult]:
        if self._platform_name != "Darwin":
            return self._failure(approved_action, "macos_required", not_executable=True)
        if approved_action.action != self.ACTION or approved_action.capability != self.CAPABILITY:
            return self._failure(approved_action, "unsupported_approved_action", not_executable=True)
        expected_status = approved_action.parameters.get("expected_authorization_status", "")
        try:
            normalized = self.validate_event(event)
        except ValueError as error:
            return self._failure(approved_action, str(error), not_executable=True)
        if expected_status not in {"authorized", "full_access", "write_only"}:
            return self._failure(approved_action, "invalid_calendar_create_contract", not_executable=True)
        result = self._attempt(normalized, expected_status)
        if result.reason is not None or not result.event_id:
            return self._failure(approved_action, result.reason or "calendar_create_failed")
        return self._execution(approved_action, ActionExecutionStatus.SUCCESS), result

    @classmethod
    def validate_event(cls, event: Mapping[str, object]) -> Mapping[str, object]:
        allowed = {"title", "start_at", "end_at", "all_day", "notes", "location", "calendar_id"}
        if set(event) - allowed:
            raise ValueError("calendar_event_contains_unsupported_fields")
        title = event.get("title")
        if not isinstance(title, str) or not title.strip() or len(title) > 500:
            raise ValueError("invalid_calendar_event_title")
        try:
            start = datetime.fromisoformat(str(event["start_at"]).replace("Z", "+00:00"))
            end = datetime.fromisoformat(str(event["end_at"]).replace("Z", "+00:00"))
        except (KeyError, ValueError):
            raise ValueError("invalid_calendar_event_time") from None
        if start.tzinfo is None or end.tzinfo is None or end <= start or end - start > cls.MAXIMUM_DURATION:
            raise ValueError("invalid_calendar_event_time")
        all_day = event.get("all_day", False)
        notes, location, calendar_id = event.get("notes", ""), event.get("location", ""), event.get("calendar_id", "")
        if not isinstance(all_day, bool) or not all(isinstance(value, str) for value in (notes, location, calendar_id)):
            raise ValueError("invalid_calendar_event_fields")
        if len(notes) > 10_000 or len(location) > 500 or len(calendar_id) > 500:
            raise ValueError("calendar_event_field_too_large")
        return {
            "title": title.strip(), "start_at": start.isoformat(), "end_at": end.isoformat(),
            "all_day": all_day, "notes": notes, "location": location, "calendar_id": calendar_id,
        }

    @staticmethod
    def _create_event(event: Mapping[str, object], expected_status: str) -> CalendarCreateResult:
        swift = shutil.which("swift")
        if swift is None:
            return CalendarCreateResult(reason="swift_unavailable")
        try:
            completed = subprocess.run(
                (swift, str(Path(__file__).with_suffix(".swift")), expected_status),
                input=json.dumps(dict(event), ensure_ascii=False), capture_output=True,
                text=True, check=False, timeout=20,
            )
            message = json.loads(completed.stdout)
        except (OSError, ValueError, subprocess.SubprocessError):
            return CalendarCreateResult(reason="native_calendar_create_unavailable")
        if message.get("status") == "success" and isinstance(message.get("event_id"), str):
            return CalendarCreateResult(event_id=message["event_id"])
        return CalendarCreateResult(reason=str(message.get("reason") or "calendar_create_failed"))

    def _failure(self, action: ApprovedAction, reason: str, *, not_executable: bool = False) -> tuple[ActionExecutionResult, CalendarCreateResult]:
        status = ActionExecutionStatus.NOT_EXECUTABLE if not_executable else ActionExecutionStatus.FAILED
        return self._execution(action, status, reason), CalendarCreateResult(reason=reason)

    @staticmethod
    def _execution(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
