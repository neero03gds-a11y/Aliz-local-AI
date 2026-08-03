from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.calendar_create_integration import CalendarCreateResult, MacOSCalendarCreateIntegration
from Platform.event_bus import EventBus
from Skills.macos_calendar_creation import MacOSCalendarCreationSkill
from test_core import _constitution


class _Platform:
    def __init__(self) -> None: self.events = EventBus()
    def discover(self): return {}
    def start_monitor(self): pass
    def stop_monitor(self): pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self): return True


def _core(directory: str):
    identities = IdentityRegistry.initialize_owner("Owner")
    auth = AuthenticationContext(identities.owner.id, AssuranceLevel.LOW)
    core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"), identity_registry=identities)
    core.start(EngineRuntime(config=EngineConfig(log_level="INFO", log_file=None), platform=_Platform(), discovery_snapshot={
        "platform": {"system": "Darwin"},
        "productivity": {"reads_content": False, "services": [{
            "service_id": "calendar", "framework_available": True,
            "application_available": True, "authorization_status": "write_only",
        }]},
    }))
    core.resume_local_session("test")
    return core, auth


def _event() -> dict[str, object]:
    start = datetime(2026, 8, 4, 9, tzinfo=timezone.utc)
    return {
        "title": "Személyes találkozó", "start_at": start.isoformat(),
        "end_at": (start + timedelta(hours=1)).isoformat(), "all_day": False,
        "notes": "Átmeneti jegyzet", "location": "Budapest", "calendar_id": "",
    }


def test_calendar_creation_uses_one_use_payload_and_payload_free_audit() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        decision = MacOSCalendarCreationSkill().propose(
            core, event=_event(), authorization_status="write_only", authentication=auth,
        )
        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None and decision.policy_requirements.level is PolicyLevel.MEDIUM
        assert "Személyes találkozó" not in repr(decision)
        issued = core.approve_action(decision.id, ExplicitActionApproval(decision.id, auth.identity_id, "test"))
        consumed, execution, result = MacOSCalendarCreationSkill.execute(
            core, issued.approved_action.id,
            MacOSCalendarCreateIntegration(platform_name="Darwin", attempt=lambda event, status: CalendarCreateResult("event-1")),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert result is not None and result.event_id == "event-1"
        assert "Személyes találkozó" not in repr(core.action_executions)
        retry, retry_execution, retry_result = MacOSCalendarCreationSkill.execute(
            core, issued.approved_action.id, MacOSCalendarCreateIntegration(platform_name="Darwin")
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None and retry_result is None
        core.stop()


def test_calendar_creation_rejects_unsupported_or_unbounded_content() -> None:
    event = _event()
    event["attendees"] = ["somebody@example.com"]
    with pytest.raises(ValueError):
        MacOSCalendarCreateIntegration.validate_event(event)
    event = _event()
    event["notes"] = "x" * 10_001
    with pytest.raises(ValueError):
        MacOSCalendarCreateIntegration.validate_event(event)
