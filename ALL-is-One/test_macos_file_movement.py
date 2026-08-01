from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.macOS.file_movement_integration import MacOSFileMovementIntegration
from Skills.macos_file_movement import MacOSFileMovementRequest, MacOSFileMovementSkill
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(source: Path, target: Path, *, capability: str = "filesystem") -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-move", "decision-move", "request-move", "macos.files.move",
        capability, "approval-move", now, now + timedelta(minutes=5),
        {"source_path": str(source), "target_path": str(target)},
    )


def test_file_can_move_and_rename_without_overwrite() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "old.txt"
        target = root / "new.txt"
        source.write_text("content", encoding="utf-8")

        result = MacOSFileMovementIntegration(
            platform_name="Darwin", home_root=root
        ).execute(_approved(source, target))

        assert result.status is ActionExecutionStatus.SUCCESS
        assert not source.exists()
        assert target.read_text(encoding="utf-8") == "content"


def test_move_refuses_collision_and_keeps_both_items() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.txt"
        target = root / "target.txt"
        source.write_text("source", encoding="utf-8")
        target.write_text("target", encoding="utf-8")

        result = MacOSFileMovementIntegration(
            platform_name="Darwin", home_root=root
        ).execute(_approved(source, target))

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert source.read_text(encoding="utf-8") == "source"
        assert target.read_text(encoding="utf-8") == "target"


def test_move_rejects_home_escape_and_folder_self_nesting() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        root = Path(home)
        source = root / "folder"
        source.mkdir()
        integration = MacOSFileMovementIntegration(platform_name="Darwin", home_root=root)

        escape = integration.execute(_approved(source, Path(outside) / "folder"))
        nested = integration.execute(_approved(source, source / "nested"))

        assert escape.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert nested.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert source.exists()


def test_move_never_runs_on_another_platform() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.txt"
        source.touch()
        called = False

        def mover(_: Path, __: Path) -> None:
            nonlocal called
            called = True

        result = MacOSFileMovementIntegration(
            mover=mover, platform_name="Windows", home_root=root
        ).execute(_approved(source, root / "target.txt"))

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert called is False


def test_skill_uses_medium_policy_active_owner_and_one_use_execution() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "before.txt"
        target = root / "after.txt"
        source.touch()
        core, authentication = _active_owner_core(directory)
        skill = MacOSFileMovementSkill()

        decision = skill.propose(
            core,
            MacOSFileMovementRequest(str(source), str(target)),
            authentication,
        )
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.status is ActionAuthorizationStatus.ISSUED
        assert issued.approved_action is not None

        consumed, execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileMovementIntegration(platform_name="Darwin", home_root=root),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert target.exists() and not source.exists()
        core.stop()
