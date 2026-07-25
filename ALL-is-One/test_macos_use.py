from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.use_integration import MacOSUseIntegration
from Platform.event_bus import EventBus
from Skills.macos_use import MacOSUseAction, MacOSUseRequest, MacOSUseSkill
from test_core import _constitution


class _FakePlatform:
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


def _ready_core(directory: str, application: Path) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
    )
    runtime = EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None),
        platform=_FakePlatform(),
        discovery_snapshot={
            "platform": {"system": "Darwin"},
            "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}},
            "ai": {"ollama": {}},
            "software": {
                "application_catalog": (
                    {
                        "name": "Test Editor",
                        "bundle_id": "example.test-editor",
                        "path": str(application),
                    },
                ),
                "tool_catalog": {},
            },
        },
    )
    core.start(runtime)
    return core, AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH)


def _approve(core: Core, decision_id: str, authentication: AuthenticationContext) -> str:
    issued = core.approve_action(
        decision_id,
        ExplicitActionApproval(decision_id, authentication.identity_id, "test.interaction"),
    )
    assert issued.status is ActionAuthorizationStatus.ISSUED
    assert issued.approved_action is not None
    return issued.approved_action.id


def test_macos_use_executes_only_the_exact_consumed_application_action() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        core, authentication = _ready_core(directory, application)
        skill = MacOSUseSkill()
        decision = skill.propose(
            core,
            MacOSUseRequest(MacOSUseAction.OPEN_APPLICATION, application_path=str(application)),
            authentication,
        )
        action_id = _approve(core, decision.id, authentication)
        commands: list[tuple[str, ...]] = []
        integration = MacOSUseIntegration(runner=commands.append, platform_name="Darwin")

        consumable, result = skill.execute(core, action_id, integration)

        assert consumable.status is ActionAuthorizationStatus.CONSUMABLE
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert commands == [("/usr/bin/open", str(application.resolve()))]
        assert core.action_executions == (result,)
        retry, retry_result = skill.execute(core, action_id, integration)
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_result is None
        core.stop()


def test_macos_use_binds_the_exact_target_and_rejects_tampered_execution_evidence() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        first = Path(directory) / "first.txt"
        second = Path(directory) / "second.txt"
        first.touch()
        second.touch()
        core, authentication = _ready_core(directory, application)
        skill = MacOSUseSkill()
        decision = skill.propose(
            core,
            MacOSUseRequest(MacOSUseAction.REVEAL_IN_FINDER, target_path=str(first)),
            authentication,
        )
        action_id = _approve(core, decision.id, authentication)
        consumed = core.consume_approved_action(action_id)
        assert consumed.approved_action is not None
        tampered = ActionExecutionResult(
            action_id,
            MacOSUseAction.REVEAL_IN_FINDER.value,
            "filesystem",
            {"target_path": str(second)},
            ActionExecutionStatus.SUCCESS,
        )

        try:
            core.record_action_execution(tampered)
        except ValueError as error:
            assert "does not match" in str(error)
        else:
            raise AssertionError("Core accepted execution evidence for a different target.")
        assert consumed.approved_action.parameters == {"target_path": str(first.resolve())}
        core.stop()


def test_macos_use_supports_visual_finder_reveal_and_default_document_open() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "design.md"
        document.touch()
        core, authentication = _ready_core(directory, application)
        skill = MacOSUseSkill()
        commands: list[tuple[str, ...]] = []
        integration = MacOSUseIntegration(runner=commands.append, platform_name="Darwin")
        for action in (MacOSUseAction.REVEAL_IN_FINDER, MacOSUseAction.OPEN_DOCUMENT):
            decision = skill.propose(
                core, MacOSUseRequest(action, target_path=str(document)), authentication
            )
            _, result = skill.execute(core, _approve(core, decision.id, authentication), integration)
            assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert commands == [
            ("/usr/bin/open", "-R", str(document.resolve())),
            ("/usr/bin/open", str(document.resolve())),
        ]
        core.stop()


def test_macos_use_rejects_applications_not_confirmed_by_platform_discovery() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        unknown = Path(directory) / "Unknown.app"
        unknown.mkdir()
        core, authentication = _ready_core(directory, application)

        try:
            MacOSUseSkill().propose(
                core,
                MacOSUseRequest(MacOSUseAction.OPEN_APPLICATION, application_path=str(unknown)),
                authentication,
            )
        except ValueError as error:
            assert "Platform Discovery" in str(error)
        else:
            raise AssertionError("Skill accepted an application absent from Platform Discovery.")
        core.stop()


def test_macos_use_does_not_attempt_a_native_open_on_another_platform() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        core, authentication = _ready_core(directory, application)
        decision = MacOSUseSkill().propose(
            core,
            MacOSUseRequest(MacOSUseAction.OPEN_APPLICATION, application_path=str(application)),
            authentication,
        )
        action_id = _approve(core, decision.id, authentication)
        called = False

        def runner(_: tuple[str, ...]) -> None:
            nonlocal called
            called = True

        _, result = MacOSUseSkill().execute(
            core, action_id, MacOSUseIntegration(runner=runner, platform_name="Windows")
        )
        assert result is not None and result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert called is False
        core.stop()
