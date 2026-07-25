from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from time import sleep

from Core.action_authorization import (
    ActionAuthorizationStatus,
    ApprovedAction,
    ApprovedActionService,
    ExplicitActionApproval,
)
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.windows.use_integration import WindowsUseIntegration
from Platform.event_bus import EventBus
from Skills.windows_use import WindowsUseAction, WindowsUseRequest, WindowsUseSkill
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


def _ready_core(
    directory: str, approved_actions: ApprovedActionService | None = None, application: Path | None = None
) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
        approved_action_service=approved_actions,
    )
    runtime = EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None),
        platform=_FakePlatform(),
        discovery_snapshot={
            "platform": {"system": "Windows"},
            "filesystem": {"home_exists": True},
            "network": {"interfaces": {"Ethernet": {}}},
            "ai": {"ollama": {}},
            "software": {"application_catalog": (() if application is None else ({"name": "Test App", "launch_path": str(application.resolve())},)), "tool_catalog": {}},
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


def test_windows_use_executes_exact_consumed_explorer_action_once() -> None:
    with TemporaryDirectory() as directory:
        target = Path(directory) / "notes.txt"
        target.touch()
        core, authentication = _ready_core(directory)
        skill = WindowsUseSkill()
        decision = skill.propose(
            core, WindowsUseRequest(WindowsUseAction.REVEAL_IN_EXPLORER, str(target)), authentication
        )
        revealed: list[Path] = []
        integration = WindowsUseIntegration(explorer_revealer=revealed.append, platform_name="Windows")

        action_id = _approve(core, decision.id, authentication)
        consumable, result = skill.execute(core, action_id, integration)

        assert consumable.status is ActionAuthorizationStatus.CONSUMABLE
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert revealed == [target.resolve()]
        retry, retry_result = skill.execute(core, action_id, integration)
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_result is None
        core.stop()


def test_windows_use_opens_only_a_discovery_confirmed_application() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "TestApp.exe"
        application.touch()
        core, authentication = _ready_core(directory, application=application)
        launched: list[Path] = []
        decision = WindowsUseSkill().propose(
            core, WindowsUseRequest(WindowsUseAction.OPEN_APPLICATION, application_path=str(application)), authentication
        )
        _, result = WindowsUseSkill().execute(
            core, _approve(core, decision.id, authentication),
            WindowsUseIntegration(application_launcher=launched.append, platform_name="Windows"),
        )
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert launched == [application.resolve()]
        core.stop()


def test_windows_use_rejects_application_absent_from_discovery() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Unknown.exe"
        application.touch()
        core, authentication = _ready_core(directory)
        try:
            WindowsUseSkill().propose(
                core, WindowsUseRequest(WindowsUseAction.OPEN_APPLICATION, application_path=str(application)), authentication
            )
        except ValueError as error:
            assert "Platform Discovery" in str(error)
        else:
            raise AssertionError("Windows Use Skill accepted an application absent from Platform Discovery.")
        core.stop()


def test_windows_use_opens_only_an_existing_document_with_default_handler() -> None:
    with TemporaryDirectory() as directory:
        document = Path(directory) / "design.md"
        document.touch()
        core, authentication = _ready_core(directory)
        opened: list[Path] = []
        decision = WindowsUseSkill().propose(
            core, WindowsUseRequest(WindowsUseAction.OPEN_DOCUMENT, str(document)), authentication
        )

        _, result = WindowsUseSkill().execute(
            core,
            _approve(core, decision.id, authentication),
            WindowsUseIntegration(document_opener=opened.append, platform_name="Windows"),
        )

        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert opened == [document.resolve()]
        core.stop()


def test_windows_use_rejects_missing_relative_folder_and_executable_targets() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        skill = WindowsUseSkill()
        for request in (
            WindowsUseRequest(WindowsUseAction.REVEAL_IN_EXPLORER),
            WindowsUseRequest(WindowsUseAction.REVEAL_IN_EXPLORER, "relative.txt"),
            WindowsUseRequest(WindowsUseAction.OPEN_DOCUMENT, directory),
        ):
            try:
                skill.propose(core, request, authentication)
            except ValueError as error:
                assert (
                    "explicit target" in str(error)
                    or "existing absolute" in str(error)
                    or "document" in str(error)
                )
            else:
                raise AssertionError("Windows Use Skill accepted an invalid target.")
        executable = Path(directory) / "unsafe.exe"
        executable.touch()
        try:
            skill.propose(
                core, WindowsUseRequest(WindowsUseAction.OPEN_DOCUMENT, str(executable)), authentication
            )
        except ValueError as error:
            assert "non-executable document" in str(error)
        else:
            raise AssertionError("Windows Use Skill accepted an executable target.")
        core.stop()


def test_windows_integration_rejects_capability_mismatch_without_native_call() -> None:
    with TemporaryDirectory() as directory:
        target = Path(directory) / "notes.txt"
        target.touch()
        called = False

        def reveal(_: Path) -> None:
            nonlocal called
            called = True

        action = ApprovedAction(
            "action", "decision", "request", WindowsUseAction.REVEAL_IN_EXPLORER.value,
            "applications", "approval", datetime.now(timezone.utc),
            datetime.now(timezone.utc) + timedelta(minutes=1),
            {"target_path": str(target.resolve())},
        )
        result = WindowsUseIntegration(explorer_revealer=reveal, platform_name="Windows").execute(action)
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert "capability" in (result.reason or "")
        assert called is False


def test_windows_use_rejects_unapproved_and_expired_actions() -> None:
    with TemporaryDirectory() as directory:
        target = Path(directory) / "notes.txt"
        target.touch()
        core, authentication = _ready_core(directory, ApprovedActionService(ttl=timedelta(microseconds=1)))
        skill = WindowsUseSkill()
        integration = WindowsUseIntegration(explorer_revealer=lambda _: None, platform_name="Windows")
        unknown, unknown_result = skill.execute(core, "not-issued", integration)
        assert unknown.status is ActionAuthorizationStatus.NOT_FOUND
        assert unknown_result is None
        decision = skill.propose(
            core, WindowsUseRequest(WindowsUseAction.REVEAL_IN_EXPLORER, str(target)), authentication
        )
        action_id = _approve(core, decision.id, authentication)
        sleep(0.02)
        expired, expired_result = skill.execute(core, action_id, integration)
        assert expired.status is ActionAuthorizationStatus.EXPIRED
        assert expired_result is None
        core.stop()
