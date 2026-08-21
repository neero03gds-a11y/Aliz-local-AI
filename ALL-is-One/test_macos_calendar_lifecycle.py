from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.fresh_authentication import FreshPlatformAuthenticationEvidence
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.calendar_lifecycle_integration import (
    CalendarLifecycleResult,
    MacOSCalendarLifecycleIntegration,
)
from Platform.event_bus import EventBus
from Skills.macos_calendar_lifecycle import MacOSCalendarLifecycleSkill
from test_core import _constitution


class _Platform:
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self):
        return {}

    def start_monitor(self) -> None:
        pass

    def stop_monitor(self) -> None:
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self) -> bool:
        return True


def _core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Owner")
    security = SecurityFoundation.initialize(identities.owner.id)
    device = security.register_device("macos:test-device")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
    )
    core.start(
        EngineRuntime(
            config=EngineConfig(log_level="INFO", log_file=None),
            platform=_Platform(),
            discovery_snapshot={
                "platform": {"system": "Darwin"},
                "productivity": {
                    "reads_content": False,
                    "services": [
                        {
                            "service_id": "calendar",
                            "framework_available": True,
                            "application_available": True,
                            "authorization_status": "full_access",
                        }
                    ],
                },
            },
        )
    )
    core.resume_local_session("test")
    return core, AuthenticationContext(
        identities.owner.id, AssuranceLevel.HIGH, device.id
    )


def _event() -> dict[str, object]:
    start = datetime(2026, 8, 14, 18, tzinfo=timezone.utc)
    return {
        "title": "Frissített személyes esemény",
        "start_at": start.isoformat(),
        "end_at": (start + timedelta(hours=1)).isoformat(),
        "all_day": False,
        "notes": "Átmeneti, auditba nem kerülő jegyzet",
        "location": "Budapest",
        "calendar_id": "",
    }


def _approve_high_risk(
    core: Core, decision_id: str, authentication: AuthenticationContext
) -> str:
    confirmation = core.prepare_high_risk_confirmation(decision_id)
    assert confirmation.request is not None
    request = core.prepare_fresh_authentication_request(
        decision_id, confirmation.request.id
    )
    now = datetime.now(timezone.utc)
    issued = core.approve_high_risk_action(
        decision_id,
        confirmation.request.id,
        ExplicitActionApproval(
            decision_id, authentication.identity_id, "test.interaction"
        ),
        FreshPlatformAuthenticationEvidence(
            "macos",
            authentication.identity_id,
            f"calendar-evidence-{decision_id}",
            now,
            now + timedelta(seconds=60),
            decision_id,
            request.challenge_id,
        ),
    )
    assert issued.status is ActionAuthorizationStatus.ISSUED
    assert issued.approved_action is not None
    return issued.approved_action.id


def test_calendar_update_is_version_bound_one_use_and_payload_free() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        skill = MacOSCalendarLifecycleSkill()
        decision = skill.propose_update(
            core,
            event_id="event-1",
            expected_last_modified="2026-08-14T17:00:00.000Z",
            event=_event(),
            authorization_status="full_access",
            authentication=authentication,
        )

        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        assert "Frissített személyes esemény" not in repr(decision)

        issued = core.approve_action(
            decision.id,
            ExplicitActionApproval(
                decision.id, authentication.identity_id, "test.interaction"
            ),
        )
        assert issued.approved_action is not None
        integration = MacOSCalendarLifecycleIntegration(
            platform_name="Darwin",
            attempt_update=lambda event, event_id, version, status: (
                CalendarLifecycleResult(
                    event_id, "2026-08-14T17:01:00.000Z"
                )
            ),
        )
        consumed, execution, result = skill.execute_update(
            core, issued.approved_action.id, integration
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None
        assert execution.status is ActionExecutionStatus.SUCCESS
        assert result is not None and result.event_id == "event-1"
        assert "Frissített személyes esemény" not in repr(core.action_executions)

        retry, retry_execution, retry_result = skill.execute_update(
            core, issued.approved_action.id, integration
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None and retry_result is None
        core.stop()


def test_calendar_update_rejects_native_version_or_target_drift() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        skill = MacOSCalendarLifecycleSkill()
        decision = skill.propose_update(
            core,
            event_id="event-1",
            expected_last_modified="2026-08-14T17:00:00.000Z",
            event=_event(),
            authorization_status="full_access",
            authentication=authentication,
        )
        issued = core.approve_action(
            decision.id,
            ExplicitActionApproval(
                decision.id, authentication.identity_id, "test.interaction"
            ),
        )
        assert issued.approved_action is not None
        _, execution, result = skill.execute_update(
            core,
            issued.approved_action.id,
            MacOSCalendarLifecycleIntegration(
                platform_name="Darwin",
                attempt_update=lambda *_: CalendarLifecycleResult(
                    reason="calendar_event_changed"
                ),
            ),
        )
        assert execution is not None
        assert execution.status is ActionExecutionStatus.FAILED
        assert result is not None and result.reason == "calendar_event_changed"
        core.stop()


def test_calendar_delete_requires_high_risk_confirmation_and_fresh_auth() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        skill = MacOSCalendarLifecycleSkill()
        decision = skill.propose_delete(
            core,
            event_id="event-1",
            expected_last_modified="2026-08-14T17:00:00.000Z",
            authorization_status="full_access",
            authentication=authentication,
        )

        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.HIGH
        assert decision.policy_requirements.requires_fresh_authentication is True

        action_id = _approve_high_risk(core, decision.id, authentication)
        consumed, execution, result = skill.execute_delete(
            core,
            action_id,
            MacOSCalendarLifecycleIntegration(
                platform_name="Darwin",
                attempt_delete=lambda event_id, version, status: (
                    CalendarLifecycleResult(event_id)
                ),
            ),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None
        assert execution.status is ActionExecutionStatus.SUCCESS
        assert result is not None and result.event_id == "event-1"
        core.stop()


def test_calendar_lifecycle_fails_closed_for_invalid_evidence_or_platform() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _core(directory)
        skill = MacOSCalendarLifecycleSkill()
        with pytest.raises(ValueError):
            skill.propose_update(
                core,
                event_id="",
                expected_last_modified="2026-08-14T17:00:00.000Z",
                event=_event(),
                authorization_status="full_access",
                authentication=authentication,
            )
        with pytest.raises(ValueError):
            skill.propose_delete(
                core,
                event_id="event-1",
                expected_last_modified="2026-08-14T17:00:00.000Z",
                authorization_status="write_only",
                authentication=authentication,
            )

        decision = skill.propose_update(
            core,
            event_id="event-1",
            expected_last_modified="2026-08-14T17:00:00.000Z",
            event=_event(),
            authorization_status="full_access",
            authentication=authentication,
        )
        issued = core.approve_action(
            decision.id,
            ExplicitActionApproval(
                decision.id, authentication.identity_id, "test.interaction"
            ),
        )
        assert issued.approved_action is not None
        _, execution, result = skill.execute_update(
            core,
            issued.approved_action.id,
            MacOSCalendarLifecycleIntegration(platform_name="Windows"),
        )
        assert execution is not None
        assert execution.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert result is not None and result.reason == "macos_required"
        core.stop()
