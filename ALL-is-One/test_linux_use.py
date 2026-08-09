from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.linux.use_integration import LinuxUseIntegration
from Platform.event_bus import EventBus
from Skills.linux_use import LinuxUseAction, LinuxUseRequest, LinuxUseSkill
from test_core import _constitution


class _FakePlatform:
    def __init__(self) -> None: self.events = EventBus()
    def discover(self): return {}
    def start_monitor(self) -> None: pass
    def stop_monitor(self) -> None: pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self) -> bool: return True


def _ready_core(directory: str, application: Path | None = None) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
    )
    catalog = () if application is None else ({"name": "Test App", "launch_path": str(application.resolve())},)
    core.start(EngineRuntime(
        EngineConfig(log_level="INFO", log_file=None), _FakePlatform(),
        {
            "platform": {"system": "Linux"}, "filesystem": {"home_exists": True},
            "network": {"interfaces": {}}, "ai": {"ollama": {}},
            "software": {"application_catalog": catalog, "tool_catalog": {}},
        },
    ))
    return core, AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH)


def _approve(core: Core, decision_id: str, authentication: AuthenticationContext) -> str:
    issued = core.approve_action(decision_id, ExplicitActionApproval(decision_id, authentication.identity_id, "test.interaction"))
    assert issued.status is ActionAuthorizationStatus.ISSUED and issued.approved_action is not None
    return issued.approved_action.id


def test_linux_use_reveals_folder_only_after_consumed_core_approval() -> None:
    with TemporaryDirectory() as directory:
        folder = Path(directory) / "folder"; folder.mkdir()
        core, authentication = _ready_core(directory)
        skill = LinuxUseSkill()
        decision = skill.propose(core, LinuxUseRequest(LinuxUseAction.REVEAL_FOLDER, str(folder)), authentication)
        revealed: list[Path] = []
        integration = LinuxUseIntegration(folder_revealer=revealed.append, platform_name="Linux")
        action_id = _approve(core, decision.id, authentication)

        consumed, result = skill.execute(core, action_id, integration)
        retry, retry_result = skill.execute(core, action_id, integration)

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert revealed == [folder.resolve()]
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED and retry_result is None
        core.stop()


def test_linux_use_opens_only_discovery_confirmed_desktop_application() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "test-app"; application.touch(mode=0o700)
        core, authentication = _ready_core(directory, application)
        launched: list[Path] = []
        skill = LinuxUseSkill()
        decision = skill.propose(core, LinuxUseRequest(LinuxUseAction.OPEN_APPLICATION, application_path=str(application)), authentication)
        _, result = skill.execute(core, _approve(core, decision.id, authentication), LinuxUseIntegration(application_launcher=launched.append, platform_name="Linux"))

        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert launched == [application.resolve()]
        core.stop()


def test_linux_use_rejects_application_absent_from_discovery() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "unknown-app"; application.touch(mode=0o700)
        core, authentication = _ready_core(directory)
        try:
            LinuxUseSkill().propose(core, LinuxUseRequest(LinuxUseAction.OPEN_APPLICATION, application_path=str(application)), authentication)
        except ValueError as error:
            assert "Platform Discovery" in str(error)
        else:
            raise AssertionError("Linux Use accepted an application absent from Discovery.")
        core.stop()


def test_linux_use_opens_only_non_executable_document() -> None:
    with TemporaryDirectory() as directory:
        document = Path(directory) / "notes.md"; document.touch()
        core, authentication = _ready_core(directory)
        opened: list[Path] = []
        skill = LinuxUseSkill()
        decision = skill.propose(core, LinuxUseRequest(LinuxUseAction.OPEN_DOCUMENT, str(document)), authentication)
        _, result = skill.execute(core, _approve(core, decision.id, authentication), LinuxUseIntegration(document_opener=opened.append, platform_name="Linux"))
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        assert opened == [document.resolve()]
        core.stop()


def test_linux_use_rejects_relative_missing_wrong_kind_and_executable_targets() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        skill = LinuxUseSkill()
        invalid = (
            LinuxUseRequest(LinuxUseAction.REVEAL_FOLDER, "relative"),
            LinuxUseRequest(LinuxUseAction.REVEAL_FOLDER, str(Path(directory) / "missing")),
            LinuxUseRequest(LinuxUseAction.OPEN_DOCUMENT, directory),
        )
        for request in invalid:
            try: skill.propose(core, request, authentication)
            except ValueError: pass
            else: raise AssertionError("Linux Use accepted an invalid target.")
        executable = Path(directory) / "unsafe.sh"; executable.touch(mode=0o700)
        try: skill.propose(core, LinuxUseRequest(LinuxUseAction.OPEN_DOCUMENT, str(executable)), authentication)
        except ValueError as error: assert "non-executable" in str(error)
        else: raise AssertionError("Linux Use accepted an executable document target.")
        core.stop()


def test_linux_integration_revalidates_capability_and_platform_without_native_call() -> None:
    with TemporaryDirectory() as directory:
        folder = Path(directory) / "folder"; folder.mkdir()
        called: list[Path] = []
        action = ApprovedAction(
            "action", "decision", "request", LinuxUseAction.REVEAL_FOLDER.value,
            "applications", "approval", datetime.now(timezone.utc),
            datetime.now(timezone.utc) + timedelta(minutes=1), {"target_path": str(folder)},
        )
        result = LinuxUseIntegration(folder_revealer=called.append, platform_name="Linux").execute(action)
        wrong_platform = LinuxUseIntegration(folder_revealer=called.append, platform_name="Darwin").execute(action)
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert wrong_platform.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert called == []
