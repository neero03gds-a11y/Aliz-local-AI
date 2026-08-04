from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.windows.file_copying_integration import WindowsFileCopyingIntegration
from Integrations.windows.file_creation_integration import WindowsFileCreationIntegration
from Skills.windows_file_copying import WindowsFileCopyingRequest, WindowsFileCopyingSkill
from Skills.windows_file_creation import (
    WindowsFileCreationAction,
    WindowsFileCreationRequest,
    WindowsFileCreationSkill,
)
from test_session_scoped_authorization import _core as _active_owner_core


def _approved_create(action: str, target: Path) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-create", "decision-create", "request-create", action,
        "filesystem", "approval-create", now, now + timedelta(minutes=5),
        {"target_path": str(target)},
    )


def _approved_copy(source: Path, target: Path, content: bytes) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-copy", "decision-copy", "request-copy",
        "windows.files.copy_file", "filesystem", "approval-copy", now,
        now + timedelta(minutes=5),
        {
            "source_path": str(source),
            "target_path": str(target),
            "source_sha256": sha256(content).hexdigest(),
            "source_bytes": str(len(content)),
        },
    )


def test_windows_create_file_and_folder_never_overwrite() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        integration = WindowsFileCreationIntegration(platform_name="Windows", home_root=root)
        file_path = root / "note.txt"
        folder_path = root / "Notes"

        file_result = integration.execute(
            _approved_create(WindowsFileCreationIntegration.CREATE_FILE, file_path)
        )
        folder_result = integration.execute(
            _approved_create(WindowsFileCreationIntegration.CREATE_FOLDER, folder_path)
        )
        collision = integration.execute(
            _approved_create(WindowsFileCreationIntegration.CREATE_FILE, file_path)
        )

        assert file_result.status is ActionExecutionStatus.SUCCESS
        assert file_path.read_bytes() == b""
        assert folder_result.status is ActionExecutionStatus.SUCCESS and folder_path.is_dir()
        assert collision.status is ActionExecutionStatus.NOT_EXECUTABLE


def test_windows_creation_rejects_home_escape_and_non_windows_execution() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        target = Path(outside) / "escape.txt"
        rejected = WindowsFileCreationIntegration(
            platform_name="Windows", home_root=Path(home)
        ).execute(_approved_create(WindowsFileCreationIntegration.CREATE_FILE, target))
        wrong_platform = WindowsFileCreationIntegration(
            platform_name="Darwin", home_root=Path(home)
        ).execute(_approved_create(WindowsFileCreationIntegration.CREATE_FILE, Path(home) / "x"))

        assert rejected.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert wrong_platform.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not target.exists()


def test_windows_text_creation_uses_opaque_one_use_payload() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        target = root / "private-note.txt"
        text = "Személyes, auditba nem kerülő szöveg."
        skill = WindowsFileCreationSkill()

        decision = skill.propose(
            core,
            WindowsFileCreationRequest(
                WindowsFileCreationAction.CREATE_TEXT_FILE, str(target), text=text
            ),
            authentication,
        )
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        assert text not in repr(decision)
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.approved_action is not None

        consumed, execution = skill.execute(
            core,
            issued.approved_action.id,
            WindowsFileCreationIntegration(platform_name="Windows", home_root=root),
        )
        retry, retry_execution = skill.execute(
            core,
            issued.approved_action.id,
            WindowsFileCreationIntegration(platform_name="Windows", home_root=root),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert target.read_text(encoding="utf-8") == text
        assert text not in repr(core.action_executions)
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None
        core.stop()


def test_windows_binary_copy_is_content_bound_and_never_overwrites() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.bin"
        target = root / "target.bin"
        content = b"\x00ALL-is-One\xff"
        source.write_bytes(content)
        integration = WindowsFileCopyingIntegration(platform_name="Windows", home_root=root)
        action = _approved_copy(source, target, content)

        result = integration.execute(action)
        collision = integration.execute(action)

        assert result.status is ActionExecutionStatus.SUCCESS
        assert target.read_bytes() == content
        assert collision.status is ActionExecutionStatus.NOT_EXECUTABLE


def test_windows_copy_stops_when_source_changes_after_review() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.txt"
        target = root / "target.txt"
        source.write_text("eredeti", encoding="utf-8")
        action = _approved_copy(source, target, b"eredeti")
        source.write_text("megváltozott", encoding="utf-8")

        result = WindowsFileCopyingIntegration(
            platform_name="Windows", home_root=root
        ).execute(action)

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not target.exists()


def test_windows_copy_skill_uses_medium_policy_and_one_use_execution() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        source = root / "source.txt"
        target = root / "copy.txt"
        source.write_text("másolandó", encoding="utf-8")
        skill = WindowsFileCopyingSkill()

        decision = skill.propose(
            core, WindowsFileCopyingRequest(str(source), str(target)), authentication
        )
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.approved_action is not None
        consumed, execution = skill.execute(
            core,
            issued.approved_action.id,
            WindowsFileCopyingIntegration(platform_name="Windows", home_root=root),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert target.read_text(encoding="utf-8") == "másolandó"
        core.stop()
