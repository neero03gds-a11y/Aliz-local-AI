from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime, timedelta, timezone

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.decision import DecisionStatus, PolicyLevel
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.fresh_authentication import FreshPlatformAuthenticationEvidence
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.shortcuts_integration import MacOSShortcutsIntegration
from Platform.event_bus import EventBus
from Skills.macos_shortcuts import MacOSShortcutRequest, MacOSShortcutsSkill
from test_core import _constitution


class _FakePlatform:
    def __init__(self, shortcuts: tuple[str, ...]) -> None:
        self.events = EventBus()
        self._shortcuts = shortcuts

    def discover(self):
        return {}

    def list_shortcuts(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        return self._shortcuts[:maximum_results]

    def start_monitor(self) -> None:
        pass

    def stop_monitor(self) -> None:
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self) -> bool:
        return True


def _ready_core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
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
            platform=_FakePlatform(("Safe Test", "Daily Briefing")),
            discovery_snapshot={
                "platform": {"system": "Darwin"},
                "filesystem": {"home_exists": True},
                "network": {"interfaces": {"en0": {}}},
                "ai": {"ollama": {}},
                "software": {
                    "application_catalog": (),
                    "tool_catalog": {"shortcuts": {"available": True}},
                },
            },
        )
    )
    core.resume_local_session("test")
    return core, AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH, device.id)


def _approve(core: Core, decision_id: str, authentication: AuthenticationContext) -> str:
    confirmation = core.prepare_high_risk_confirmation(decision_id)
    assert confirmation.request is not None
    request = core.prepare_fresh_authentication_request(decision_id, confirmation.request.id)
    now = datetime.now(timezone.utc)
    issued = core.approve_high_risk_action(
        decision_id,
        confirmation.request.id,
        ExplicitActionApproval(decision_id, authentication.identity_id, "test.interaction"),
        FreshPlatformAuthenticationEvidence(
            "macos", authentication.identity_id, f"test-evidence-{decision_id}", now,
            now + timedelta(seconds=60), decision_id, request.challenge_id,
        ),
    )
    assert issued.status is ActionAuthorizationStatus.ISSUED
    assert issued.approved_action is not None
    return issued.approved_action.id


def test_shortcut_execution_requires_high_policy_and_runs_only_the_exact_catalog_name() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        skill = MacOSShortcutsSkill()
        decision = skill.propose(
            core, MacOSShortcutRequest("Safe Test"), authentication
        )
        assert decision.status is DecisionStatus.APPROVAL_REQUIRED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.HIGH
        assert decision.policy_requirements.requires_active_local_session is True

        commands: list[tuple[str, ...]] = []
        integration = MacOSShortcutsIntegration(
            runner=commands.append,
            catalog_provider=lambda: ("Safe Test",),
            platform_name="Darwin",
        )
        consumed, result = skill.execute(core, _approve(core, decision.id, authentication), integration)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert commands == [("/usr/bin/shortcuts", "run", "Safe Test")]
        assert core.action_executions == (result,)
        core.stop()


def test_shortcut_execution_rejects_unknown_names_before_core_proposal() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        try:
            MacOSShortcutsSkill().propose(
                core, MacOSShortcutRequest("Unlisted Shortcut"), authentication
            )
        except ValueError as error:
            assert "Platform Discovery" in str(error)
        else:
            raise AssertionError("A Shortcut absent from the current catalog was accepted.")
        core.stop()


def test_shortcut_execution_rechecks_the_catalog_after_approval() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        skill = MacOSShortcutsSkill()
        decision = skill.propose(core, MacOSShortcutRequest("Safe Test"), authentication)
        commands: list[tuple[str, ...]] = []
        integration = MacOSShortcutsIntegration(
            runner=commands.append,
            catalog_provider=lambda: (),
            platform_name="Darwin",
        )
        _, result = skill.execute(core, _approve(core, decision.id, authentication), integration)
        assert result is not None and result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert result.reason is not None and "no longer present" in result.reason
        assert commands == []
        core.stop()


def test_shortcut_integration_cannot_run_on_another_platform() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        decision = MacOSShortcutsSkill().propose(
            core, MacOSShortcutRequest("Safe Test"), authentication
        )
        called = False

        def runner(_: tuple[str, ...]) -> None:
            nonlocal called
            called = True

        _, result = MacOSShortcutsSkill().execute(
            core,
            _approve(core, decision.id, authentication),
            MacOSShortcutsIntegration(runner=runner, platform_name="Windows"),
        )
        assert result is not None and result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert called is False
        core.stop()
