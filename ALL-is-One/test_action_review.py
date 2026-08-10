from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry
from Core.Identity.local_platform_authentication import (
    LocalPlatformAuthenticationSnapshot,
    LocalPlatformAuthenticationStatus,
)
from Core.Identity.security import SecurityFoundation
from Core.core import Core
from Core.decision import PolicyLevel
from Core.task_context import (
    TaskContextFact,
    TaskContextPack,
    TaskContextReviewStatus,
    TaskContextScope,
)
from Core.skill_runtime import SkillRuntime
from Engine.runtime import EngineConfig, EngineRuntime
from Integrations.macOS.use_integration import MacOSUseIntegration
from Integrations.macOS.window_management_integration import MacOSWindowManagementIntegration
from Integrations.macOS.file_disposition_integration import MacOSFileDispositionIntegration
from Integrations.macOS.file_creation_integration import MacOSFileCreationIntegration
from Integrations.macOS.file_copying_integration import MacOSFileCopyingIntegration
from Integrations.macOS.file_movement_integration import MacOSFileMovementIntegration
from Integrations.macOS.file_editing_integration import MacOSFileEditingIntegration
from Integrations.macOS.file_picker_integration import FilePickerResult, MacOSFilePickerIntegration
from Interaction.action_review import ActionReviewStatus, MacOSActionReviewService
from Platform.event_bus import EventBus
from Platform.foreground import ForegroundApplicationSnapshot, ForegroundWindowFact
from Platform.clipboard import ClipboardMetadataSnapshot
from Skills.workspace_project_orientation import WorkspaceProjectOrientationSkill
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

    def read_foreground_application(self) -> ForegroundApplicationSnapshot:
        return ForegroundApplicationSnapshot(
            "macos",
            datetime.now(timezone.utc),
            4321,
            "Test Editor",
            "example.test-editor",
            "regular",
            ForegroundWindowFact(123, 4321, 10, 20, 900, 700, True),
            "test_foreground",
        )

    def read_clipboard_metadata(self) -> ClipboardMetadataSnapshot:
        return ClipboardMetadataSnapshot(
            "macos", datetime.now(timezone.utc), 7, ("text",), True, "test_clipboard"
        )


class _AuthenticationService:
    def __init__(self, snapshot: LocalPlatformAuthenticationSnapshot) -> None:
        self.snapshot = snapshot

    def inspect(self) -> LocalPlatformAuthenticationSnapshot:
        return self.snapshot


def _ready_core(
    directory: str,
    application: Path,
    document: Path,
    *,
    active: bool = True,
    assurance: AssuranceLevel = AssuranceLevel.LOW,
) -> Core:
    identities = IdentityRegistry.initialize_owner("Test owner")
    security = SecurityFoundation.initialize(identities.owner.id)
    device_id = "macos:test"
    if assurance is AssuranceLevel.HIGH:
        device_id = security.register_device(device_id).id
    authentication = AuthenticationContext(identities.owner.id, assurance, device_id)
    snapshot = LocalPlatformAuthenticationSnapshot(
        LocalPlatformAuthenticationStatus.ACTIVE if active else LocalPlatformAuthenticationStatus.RESTRICTED,
        "Test owner context is active." if active else "The ALL-is-One local session is restricted.",
        datetime.now(timezone.utc),
        authentication if active else None,
    )
    core = Core(
        constitution_path=_constitution(Path(directory) / "constitution.md"),
        identity_registry=identities,
        security_foundation=security,
        local_platform_authentication_service=_AuthenticationService(snapshot),
        skill_runtime=SkillRuntime((WorkspaceProjectOrientationSkill(),)),
    )
    runtime = EngineRuntime(
        config=EngineConfig(log_level="INFO", log_file=None),
        platform=_FakePlatform(),
        discovery_snapshot={
            "platform": {"system": "Darwin"},
            "filesystem": {"home_exists": True},
            "network": {"interfaces": {"en0": {}}},
            "accessibility": {"process_trusted": True},
            "clipboard": {
                "change_count": 7,
                "categories": ("text",),
                "has_content": True,
                "reads_content": False,
            },
            "productivity": {
                "reads_content": False,
                "services": ({
                    "service_id": "calendar",
                    "framework_available": True,
                    "application_available": True,
                    "authorization_status": "full_access",
                },),
            },
            "ai": {"ollama": {}},
            "software": {
                "application_catalog": (
                    {"name": "Test Editor", "bundle_id": "example.test-editor", "path": str(application)},
                ),
                "tool_catalog": {},
            },
        },
    )
    core.start(runtime)
    return core


def test_action_review_proposes_before_it_can_execute() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        commands: list[tuple[str, ...]] = []
        review = MacOSActionReviewService(
            integration=MacOSUseIntegration(runner=commands.append, platform_name="Darwin")
        )
        catalog = review.catalog(core)
        assert catalog["owner_context"]["assurance"] == "low"
        assert catalog["applications"] == ({"name": "Test Editor", "path": str(application)},)

        proposal = review.propose(
            core, action="macos.finder.reveal", target_path=str(document)
        )
        assert proposal.status is ActionReviewStatus.PROPOSED
        assert proposal.decision_id is not None
        assert proposal.parameters == {"target_path": str(document.resolve())}
        assert commands == []
        decision = core.decision_log[-1]
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.LOW

        executed = review.approve_and_execute(core, proposal.decision_id)
        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands == [("/usr/bin/open", "-R", str(document.resolve()))]
        core.stop()


def test_action_review_routes_foreground_window_through_core_before_execution() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        commands: list[tuple[str, ...]] = []
        review = MacOSActionReviewService(
            window_integration=MacOSWindowManagementIntegration(
                swift_binary="/usr/bin/swift",
                runner=commands.append,
                platform_name="Darwin",
            )
        )

        proposal = review.propose(core, action="macos.window.minimize")

        assert proposal.status is ActionReviewStatus.PROPOSED
        assert proposal.parameters == {
            "owner_pid": "4321",
            "window_id": "123",
            "x": "10",
            "y": "20",
            "width": "900",
            "height": "700",
        }
        assert commands == []

        executed = review.approve_and_execute(core, proposal.decision_id or "")

        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands[0][0] == "/usr/bin/swift"
        assert commands[0][2:] == (
            "minimize", "4321", "123", "10", "20", "900", "700"
        )
        core.stop()


def test_action_review_moves_file_to_trash_only_after_approval() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        application = root / "Test Editor.app"
        application.mkdir()
        document = root / "notes.md"
        document.write_text("teszt", encoding="utf-8")
        trash_root = root / ".Trash"
        trash_root.mkdir()
        core = _ready_core(directory, application, document)
        core.resume_local_session("test")
        commands: list[tuple[str, ...]] = []
        review = MacOSActionReviewService(
            file_disposition_integration=MacOSFileDispositionIntegration(
                runner=commands.append,
                platform_name="Darwin",
                trash_root=trash_root,
            )
        )

        proposal = review.propose(
            core, action="macos.files.trash", target_path=str(document)
        )

        assert proposal.status is ActionReviewStatus.PROPOSED
        assert commands == []
        executed = review.approve_and_execute(core, proposal.decision_id or "")
        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands[0][-1] == str(document.resolve())
        core.stop()


def test_action_review_creates_copies_and_moves_only_exact_absent_targets() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        application = root / "Test Editor.app"
        application.mkdir()
        document = root / "notes.md"
        document.write_text("teszt", encoding="utf-8")
        core = _ready_core(
            directory, application, document, assurance=AssuranceLevel.HIGH
        )
        core.resume_local_session("test")
        recovery_root = root / "recovery"
        review = MacOSActionReviewService(
            file_creation_integration=MacOSFileCreationIntegration(
                platform_name="Darwin", home_root=root
            ),
            file_copying_integration=MacOSFileCopyingIntegration(
                platform_name="Darwin", home_root=root
            ),
            file_movement_integration=MacOSFileMovementIntegration(
                platform_name="Darwin", home_root=root
            ),
            file_editing_integration=MacOSFileEditingIntegration(
                platform_name="Darwin", home_root=root, recovery_root=recovery_root
            ),
            file_editing_recovery_root=recovery_root,
            file_picker_integration=MacOSFilePickerIntegration(
                platform_name="Darwin",
                attempt=lambda kind, multiple, maximum: FilePickerResult((str(moved),)),
            ),
        )

        created = root / "created.txt"
        proposal = review.propose(
            core,
            action="macos.files.create_text_file",
            target_path=str(created),
            text="új tartalom",
        )
        assert proposal.status is ActionReviewStatus.PROPOSED
        assert not created.exists()
        assert review.approve_and_execute(core, proposal.decision_id or "").status is ActionReviewStatus.EXECUTED
        assert created.read_text(encoding="utf-8") == "új tartalom"

        copied = root / "copied.txt"
        proposal = review.propose(
            core,
            action="macos.files.copy_file",
            source_path=str(created),
            target_path=str(copied),
        )
        assert not copied.exists()
        assert review.approve_and_execute(core, proposal.decision_id or "").status is ActionReviewStatus.EXECUTED
        assert copied.read_text(encoding="utf-8") == "új tartalom"

        moved = root / "moved.txt"
        proposal = review.propose(
            core,
            action="macos.files.move",
            source_path=str(copied),
            target_path=str(moved),
        )
        assert review.approve_and_execute(core, proposal.decision_id or "").status is ActionReviewStatus.EXECUTED
        assert moved.exists() and not copied.exists()

        proposal = review.propose(
            core,
            action="macos.files.replace_text",
            target_path=str(moved),
            text="módosított tartalom",
        )
        assert moved.read_text(encoding="utf-8") == "új tartalom"
        assert review.approve_and_execute(core, proposal.decision_id or "").status is ActionReviewStatus.EXECUTED
        assert moved.read_text(encoding="utf-8") == "módosított tartalom"
        recovery_files = tuple(recovery_root.iterdir())
        assert len(recovery_files) == 1
        assert recovery_files[0].read_text(encoding="utf-8") == "új tartalom"

        proposal = review.propose(
            core,
            action="macos.files.present_picker",
            selection_kind="file",
        )
        assert proposal.status is ActionReviewStatus.PROPOSED, proposal
        selected = review.approve_and_execute(core, proposal.decision_id or "")
        assert selected.status is ActionReviewStatus.EXECUTED
        assert selected.parameters is not None
        assert selected.parameters["selected_paths"] == (str(moved.resolve()),)
        assert str(moved.resolve()) not in str(core.action_executions[-1])
        core.stop()


def test_action_review_never_proposes_when_the_local_owner_context_is_not_active() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document, active=False)
        commands: list[tuple[str, ...]] = []
        review = MacOSActionReviewService(
            integration=MacOSUseIntegration(runner=commands.append, platform_name="Darwin")
        )

        proposal = review.propose(
            core, action="macos.document.open", target_path=str(document)
        )
        assert proposal.status is ActionReviewStatus.REJECTED
        assert proposal.decision_id is None
        assert commands == []
        core.stop()


def test_core_owns_task_context_review_lifecycle() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        pack = TaskContextPack(
            "test-task",
            (TaskContextFact("project_type", "Python", "test", TaskContextScope.WORKSPACE),),
        )

        review = core.prepare_task_context_review(pack, provider_id="openai", model="test-model")
        approved = core.approve_task_context_review(
            review.review_id, provider_id="openai", model="test-model"
        )
        assert approved.status is TaskContextReviewStatus.APPROVED
        core.stop()


def test_core_prepares_context_only_from_verified_workspace_orientation() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        application = root / "Test Editor.app"
        application.mkdir()
        document = root / "notes.md"
        document.write_text("private note", encoding="utf-8")
        workspace = root / "ALL-is-One_Project"
        workspace.mkdir()
        (workspace / "main.py").write_text("private source", encoding="utf-8")
        core = _ready_core(directory, application, document)

        review = core.prepare_workspace_context_review(
            str(workspace), provider_id="openai", model="test-model"
        )
        values = {item["key"]: item["value"] for item in review.display()["facts"]}
        assert values["workspace_name"] == "ALL-is-One_Project"
        assert str(workspace) not in str(review.display())
        assert "main.py" not in str(review.display())
        core.stop()


def test_action_review_opens_one_selected_workspace_with_one_known_application() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        workspace = Path(directory) / "ALL-is-One_Project"
        workspace.mkdir()
        core = _ready_core(directory, application, document)
        commands: list[tuple[str, ...]] = []
        review = MacOSActionReviewService(
            integration=MacOSUseIntegration(runner=commands.append, platform_name="Darwin")
        )

        executed = review.open_selected_candidate_in_application(
            core, str(workspace), str(application)
        )

        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands == [("/usr/bin/open", "-a", str(application.resolve()), str(workspace.resolve()))]
        core.stop()


def test_action_review_opens_one_platform_discovered_application() -> None:
    with TemporaryDirectory() as directory:
        application = Path(directory) / "Test Editor.app"
        application.mkdir()
        document = Path(directory) / "notes.md"
        document.touch()
        core = _ready_core(directory, application, document)
        commands: list[tuple[str, ...]] = []
        review = MacOSActionReviewService(
            integration=MacOSUseIntegration(runner=commands.append, platform_name="Darwin")
        )

        executed = review.open_selected_application(core, str(application))

        assert executed.status is ActionReviewStatus.EXECUTED
        assert commands == [("/usr/bin/open", str(application.resolve()))]
        core.stop()
