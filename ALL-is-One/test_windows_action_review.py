from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.local_platform_authentication import LocalPlatformAuthenticationSnapshot, LocalPlatformAuthenticationStatus
from Core.Identity.security import SecurityFoundation
from Core.core import Core
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.windows.use_integration import WindowsUseIntegration
from Interaction.action_review import ActionReviewStatus, WindowsActionReviewService
from Platform.event_bus import EventBus
from test_core import _constitution


class _Platform:
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self): return {}
    def start_monitor(self): pass
    def stop_monitor(self): pass
    def subscribe_events(self, handler): return self.events.subscribe(handler)
    def is_supported(self): return True


class _Authentication:
    def __init__(self, authentication: AuthenticationContext | None) -> None:
        self._authentication = authentication

    def inspect(self) -> LocalPlatformAuthenticationSnapshot:
        return LocalPlatformAuthenticationSnapshot(
            LocalPlatformAuthenticationStatus.ACTIVE if self._authentication else LocalPlatformAuthenticationStatus.RESTRICTED,
            "active" if self._authentication else "restricted",
            datetime.now(timezone.utc),
            self._authentication,
        )


def _core(directory: str, application: Path, *, active: bool = True) -> Core:
    identities = IdentityRegistry.initialize_owner("Test owner")
    authentication = AuthenticationContext(identities.owner.id, AssuranceLevel.LOW, "windows:test") if active else None
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
        local_platform_authentication_service=_Authentication(authentication),
    )
    core.start(EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None), platform=_Platform(),
        discovery_snapshot={
            "platform": {"system": "Windows"}, "filesystem": {"home_exists": True},
            "network": {"interfaces": {"Ethernet": {}}}, "ai": {"ollama": {}},
            "software": {"application_catalog": ({"name": "Test app", "launch_path": str(application.resolve())},), "tool_catalog": {}},
        },
    ))
    return core


def test_windows_action_review_proposes_then_consumes_one_explorer_action() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        application = root / "TestApp.exe"
        document = root / "notes.txt"
        application.touch(); document.touch()
        core = _core(directory, application)
        revealed: list[Path] = []
        review = WindowsActionReviewService(integration=WindowsUseIntegration(explorer_revealer=revealed.append, platform_name="Windows"))

        proposal = review.propose(core, action="windows.explorer.reveal", target_path=str(document))
        assert proposal.status is ActionReviewStatus.PROPOSED
        assert proposal.decision_id is not None
        assert revealed == []
        executed = review.approve_and_execute(core, proposal.decision_id)
        assert executed.status is ActionReviewStatus.EXECUTED
        assert revealed == [document.resolve()]
        retry = review.approve_and_execute(core, proposal.decision_id)
        assert retry.status is ActionReviewStatus.FAILED
        core.stop()


def test_windows_action_review_requires_active_owner_and_discovered_executable() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "TestApp.exe"
        application.touch()
        inactive = _core(directory, application, active=False)
        assert WindowsActionReviewService().propose(
            inactive, action="windows.application.open", application_path=str(application)
        ).status is ActionReviewStatus.REJECTED
        inactive.stop()

        active = _core(directory, application)
        catalog = WindowsActionReviewService().catalog(active)
        assert catalog["applications"] == ({"name": "Test app", "path": str(application.resolve())},)
        assert len(catalog["actions"]) == 3
        active.stop()
