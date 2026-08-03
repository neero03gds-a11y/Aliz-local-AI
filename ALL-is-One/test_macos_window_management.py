from datetime import datetime, timedelta, timezone

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.core import Core
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.security import SecurityFoundation
from Core.integration_catalog import IntegrationCatalog
from Core.operation_contract import OperationContractCatalog, OperationRequest
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.window_management_integration import MacOSWindowManagementIntegration
from Platform.event_bus import EventBus
from Platform.foreground import ForegroundApplicationSnapshot, ForegroundWindowFact
from Skills.macos_window_management import MacOSWindowAction, MacOSWindowManagementSkill, MacOSWindowRequest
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


def _ready_core(directory: str) -> tuple[Core, AuthenticationContext]:
    identities = IdentityRegistry.initialize_owner("Test owner")
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=SecurityFoundation.initialize(identities.owner.id),
    )
    core.start(
        EngineRuntime(
            config=EngineConfig(log_level="INFO", log_file=None),
            platform=_FakePlatform(),
            discovery_snapshot={
                "platform": {"system": "Darwin"},
                "accessibility": {"process_trusted": True, "prompt_started": False},
            },
        )
    )
    return core, AuthenticationContext(identities.owner.id, AssuranceLevel.HIGH)


def _approved(
    action: str = "macos.window.minimize",
    *,
    capability: str = "window_management",
    extra_parameters: dict[str, str] | None = None,
) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    parameters = {
        "owner_pid": "42", "window_id": "7", "x": "10.0", "y": "20.0",
        "width": "900.0", "height": "700.0",
    }
    parameters.update(extra_parameters or {})
    return ApprovedAction(
        "window-action", "decision", "request", action, capability, "approval",
        now, now + timedelta(minutes=5), parameters,
    )


def _approved_bounds(*, width: str = "640.0", height: str = "480.0") -> ApprovedAction:
    return _approved(
        "macos.window.set_bounds",
        extra_parameters={
            "target_x": "100.0",
            "target_y": "120.0",
            "target_width": width,
            "target_height": height,
        },
    )


def test_window_contracts_are_registered_and_catalogued() -> None:
    catalog = OperationContractCatalog()
    contract, capability = catalog.resolve(
        OperationRequest(
            "macos.window.minimize", "test",
            {"owner_pid": "42", "window_id": "7", "x": "10", "y": "20", "width": "900", "height": "700"},
        )
    )
    assert contract.kind.value == "window"
    assert capability == "window_management"
    assert IntegrationCatalog().supports("macos.window_management", "macos.window.restore")


def test_integration_translates_only_exact_approved_snapshot_to_fixed_helper() -> None:
    commands: list[tuple[str, ...]] = []
    result = MacOSWindowManagementIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Darwin"
    ).execute(_approved())
    assert result.status is ActionExecutionStatus.SUCCESS
    assert commands[0][2:] == ("minimize", "42", "7", "10.0", "20.0", "900.0", "700.0")


def test_integration_translates_exact_target_bounds_and_fullscreen_operations() -> None:
    commands: list[tuple[str, ...]] = []
    integration = MacOSWindowManagementIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Darwin"
    )
    bounds_result = integration.execute(_approved_bounds())
    fullscreen_result = integration.execute(_approved("macos.window.enter_fullscreen"))
    assert bounds_result.status is ActionExecutionStatus.SUCCESS
    assert fullscreen_result.status is ActionExecutionStatus.SUCCESS
    assert commands[0][2:] == (
        "set_bounds", "42", "7", "10.0", "20.0", "900.0", "700.0",
        "100.0", "120.0", "640.0", "480.0",
    )
    assert commands[1][2] == "enter_fullscreen"


def test_integration_rejects_non_positive_or_extreme_target_bounds() -> None:
    integration = MacOSWindowManagementIntegration(
        swift_binary="/usr/bin/swift", runner=lambda _: None, platform_name="Darwin"
    )
    assert integration.execute(_approved_bounds(width="0")).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert integration.execute(_approved_bounds(height="100001")).status is ActionExecutionStatus.NOT_EXECUTABLE


def test_integration_rejects_wrong_capability_platform_and_missing_snapshot() -> None:
    commands: list[tuple[str, ...]] = []
    integration = MacOSWindowManagementIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Darwin"
    )
    assert integration.execute(_approved(capability="applications")).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert MacOSWindowManagementIntegration(
        swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Windows"
    ).execute(_approved()).status is ActionExecutionStatus.NOT_EXECUTABLE
    incomplete = _approved()
    object.__setattr__(incomplete, "parameters", {"owner_pid": "42"})
    assert integration.execute(incomplete).status is ActionExecutionStatus.NOT_EXECUTABLE
    assert commands == []


def test_snapshot_shape_for_window_skill_is_content_free() -> None:
    snapshot = ForegroundApplicationSnapshot(
        "macos", datetime.now(timezone.utc), 42, "Example", "example.app", "0",
        ForegroundWindowFact(7, 42, 10, 20, 900, 700, True), "test",
    )
    assert snapshot.reads_window_content is False
    assert snapshot.frontmost_window is not None


def test_window_skill_uses_core_approval_one_use_execution_and_exact_snapshot() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        snapshot = ForegroundApplicationSnapshot(
            "macos", datetime.now(timezone.utc), 42, "Example", "example.app", "0",
            ForegroundWindowFact(7, 42, 10, 20, 900, 700, True), "test",
        )
        skill = MacOSWindowManagementSkill()
        decision = skill.propose(
            core, MacOSWindowRequest(MacOSWindowAction.MINIMIZE, snapshot), authentication
        )
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level.value == "low"
        issued = core.approve_action(
            decision.id,
            ExplicitActionApproval(decision.id, authentication.identity_id, "test.interaction"),
        )
        assert issued.status is ActionAuthorizationStatus.ISSUED
        assert issued.approved_action is not None
        commands: list[tuple[str, ...]] = []
        integration = MacOSWindowManagementIntegration(
            swift_binary="/usr/bin/swift", runner=commands.append, platform_name="Darwin"
        )
        consumed, result = skill.execute(core, issued.approved_action.id, integration)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert result is not None and result.status is ActionExecutionStatus.SUCCESS
        retry, retry_result = skill.execute(core, issued.approved_action.id, integration)
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_result is None
        assert len(commands) == 1
        core.stop()


def test_window_skill_requires_target_bounds_only_for_set_bounds() -> None:
    with TemporaryDirectory() as directory:
        core, authentication = _ready_core(directory)
        snapshot = ForegroundApplicationSnapshot(
            "macos", datetime.now(timezone.utc), 42, "Example", "example.app", "0",
            ForegroundWindowFact(7, 42, 10, 20, 900, 700, True), "test",
        )
        skill = MacOSWindowManagementSkill()
        decision = skill.propose(
            core,
            MacOSWindowRequest(MacOSWindowAction.SET_BOUNDS, snapshot, (100, 120, 640, 480)),
            authentication,
        )
        assert decision.action_proposal is not None
        assert decision.action_proposal.parameters["target_width"] == "640"
        try:
            skill.propose(
                core,
                MacOSWindowRequest(MacOSWindowAction.ENTER_FULLSCREEN, snapshot, (0, 0, 1, 1)),
                authentication,
            )
        except ValueError as error:
            assert "Only set-bounds" in str(error)
        else:
            raise AssertionError("Fullscreen accepted unrelated target bounds.")
        core.stop()
