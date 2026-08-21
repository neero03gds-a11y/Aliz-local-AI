"""One bounded macOS calendar read with non-persistent event payloads."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


@dataclass(frozen=True, slots=True)
class CalendarEventResult:
    event_id: str
    title: str
    start_at: datetime
    end_at: datetime
    all_day: bool
    calendar_title: str
    last_modified: str = ""


@dataclass(frozen=True, slots=True)
class CalendarReadResult:
    events: tuple[CalendarEventResult, ...] = ()
    reason: str | None = None


class MacOSCalendarReadIntegration:
    ACTION = "macos.calendar.read_events"
    CAPABILITY = "calendar"
    MAXIMUM_RESULTS = 100
    MAXIMUM_WINDOW = timedelta(days=31)

    def __init__(self, *, attempt: Callable[[datetime, datetime, int, str], CalendarReadResult] | None = None, platform_name: str | None = None) -> None:
        self._attempt = attempt or self._read_events
        self._platform_name = platform_name or platform.system()

    def execute(self, approved_action: ApprovedAction) -> tuple[ActionExecutionResult, CalendarReadResult]:
        if self._platform_name != "Darwin":
            return self._failure(approved_action, "macos_required")
        if approved_action.action != self.ACTION or approved_action.capability != self.CAPABILITY:
            return self._failure(approved_action, "unsupported_approved_action", not_executable=True)
        try:
            start_at = datetime.fromisoformat(approved_action.parameters["start_at"].replace("Z", "+00:00"))
            end_at = datetime.fromisoformat(approved_action.parameters["end_at"].replace("Z", "+00:00"))
            maximum = int(approved_action.parameters["maximum_results"])
            expected_status = approved_action.parameters["expected_authorization_status"]
        except (KeyError, TypeError, ValueError):
            return self._failure(approved_action, "invalid_calendar_read_contract", not_executable=True)
        if (
            start_at.tzinfo is None or end_at.tzinfo is None or end_at <= start_at
            or end_at - start_at > self.MAXIMUM_WINDOW
            or not 0 < maximum <= self.MAXIMUM_RESULTS
            or expected_status not in {"authorized", "full_access"}
        ):
            return self._failure(approved_action, "invalid_calendar_read_contract", not_executable=True)
        outcome = self._attempt(start_at, end_at, maximum, expected_status)
        if outcome.reason is not None:
            return self._failure(approved_action, outcome.reason)
        if len(outcome.events) > maximum or any(
            event.start_at.tzinfo is None or event.end_at.tzinfo is None
            or event.end_at < event.start_at or not event.event_id.strip()
            for event in outcome.events
        ):
            return self._failure(approved_action, "calendar_result_mismatch")
        return self._execution(approved_action, ActionExecutionStatus.SUCCESS), outcome

    @staticmethod
    def _read_events(start_at: datetime, end_at: datetime, maximum: int, expected_status: str) -> CalendarReadResult:
        swift = shutil.which("swift")
        if swift is None:
            return CalendarReadResult(reason="swift_unavailable")
        try:
            completed = subprocess.run(
                (swift, str(Path(__file__).with_suffix(".swift")), start_at.isoformat(), end_at.isoformat(), str(maximum), expected_status),
                stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False, timeout=20,
            )
            message = json.loads(completed.stdout)
            if message.get("status") != "success" or message.get("prompt_started") is not False:
                return CalendarReadResult(reason=str(message.get("reason") or "calendar_read_failed"))
            events = tuple(
                CalendarEventResult(
                    str(item["event_id"]), str(item["title"]),
                    datetime.fromisoformat(str(item["start_at"]).replace("Z", "+00:00")),
                    datetime.fromisoformat(str(item["end_at"]).replace("Z", "+00:00")),
                    bool(item["all_day"]), str(item["calendar_title"]),
                    str(item.get("last_modified") or ""),
                )
                for item in message["events"]
            )
            return CalendarReadResult(events)
        except (OSError, KeyError, TypeError, ValueError, subprocess.SubprocessError):
            return CalendarReadResult(reason="native_calendar_read_unavailable")

    def _failure(self, action: ApprovedAction, reason: str, *, not_executable: bool = False) -> tuple[ActionExecutionResult, CalendarReadResult]:
        status = ActionExecutionStatus.NOT_EXECUTABLE if not_executable else ActionExecutionStatus.FAILED
        return self._execution(action, status, reason), CalendarReadResult(reason=reason)

    @staticmethod
    def _execution(action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None) -> ActionExecutionResult:
        return ActionExecutionResult(action.id, action.action, action.capability, action.parameters, status, reason)
