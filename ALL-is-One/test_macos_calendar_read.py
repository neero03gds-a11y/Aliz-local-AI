from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from Core.action_authorization import ExplicitActionApproval
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.calendar_read_integration import CalendarEventResult, CalendarReadResult, MacOSCalendarReadIntegration
from Platform.event_bus import EventBus
from Skills.macos_calendar import MacOSCalendarReadRequest, MacOSCalendarSkill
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
        "productivity": {
            "reads_content": False,
            "services": [{
                "service_id": "calendar", "framework_available": True,
                "application_available": True, "authorization_status": "full_access",
            }],
        },
    }))
    core.resume_local_session("test")
    return core, auth


def test_calendar_read_is_bounded_medium_and_payload_free_in_audit() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        start = datetime(2026, 8, 3, tzinfo=timezone.utc)
        request = MacOSCalendarReadRequest(start, start + timedelta(days=7), 10, "full_access", auth)
        decision = MacOSCalendarSkill().propose_read(core, request)
        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None and decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.approve_action(decision.id, ExplicitActionApproval(decision.id, auth.identity_id, "test"))
        event = CalendarEventResult("event-1", "Személyes esemény", start, start + timedelta(hours=1), False, "Saját")
        _, execution, result = MacOSCalendarSkill.execute(
            core, issued.approved_action.id,
            MacOSCalendarReadIntegration(platform_name="Darwin", attempt=lambda *_: CalendarReadResult((event,))),
        )
        assert execution is not None and result is not None and result.events == (event,)
        assert "Személyes esemény" not in repr(core.action_executions)
        core.stop()


def test_calendar_read_rejects_missing_authorization_and_oversized_window() -> None:
    with TemporaryDirectory() as directory:
        core, auth = _core(directory)
        start = datetime.now(timezone.utc)
        with pytest.raises(ValueError):
            MacOSCalendarSkill().propose_read(core, MacOSCalendarReadRequest(start, start + timedelta(days=1), 10, "not_determined", auth))
        with pytest.raises(ValueError):
            MacOSCalendarSkill().propose_read(core, MacOSCalendarReadRequest(start, start + timedelta(days=32), 10, "full_access", auth))
        core.stop()
