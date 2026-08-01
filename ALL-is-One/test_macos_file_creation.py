from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.macOS.file_creation_integration import MacOSFileCreationIntegration
from Skills.macos_file_creation import (
    MacOSFileCreationAction,
    MacOSFileCreationRequest,
    MacOSFileCreationSkill,
)
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(action: str, target: Path, *, capability: str = "filesystem") -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-create", "decision-create", "request-create", action, capability,
        "approval-create", now, now + timedelta(minutes=5), {"target_path": str(target)},
    )


def test_create_file_and_folder_are_atomic_and_do_not_overwrite() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        integration = MacOSFileCreationIntegration(platform_name="Darwin", home_root=root)
        file_path = root / "note.txt"
        folder_path = root / "Notes"

        file_result = integration.execute(
            _approved(MacOSFileCreationIntegration.CREATE_FILE, file_path)
        )
        folder_result = integration.execute(
            _approved(MacOSFileCreationIntegration.CREATE_FOLDER, folder_path)
        )

        assert file_result.status is ActionExecutionStatus.SUCCESS
        assert file_path.is_file() and file_path.read_bytes() == b""
        assert folder_result.status is ActionExecutionStatus.SUCCESS
        assert folder_path.is_dir()

        collision = integration.execute(
            _approved(MacOSFileCreationIntegration.CREATE_FILE, file_path)
        )
        assert collision.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert "absent" in (collision.reason or "")


def test_creation_is_restricted_to_the_configured_home_tree() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        integration = MacOSFileCreationIntegration(
            platform_name="Darwin", home_root=Path(home)
        )

        result = integration.execute(
            _approved(
                MacOSFileCreationIntegration.CREATE_FILE,
                Path(outside) / "escape.txt",
            )
        )

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert "home tree" in (result.reason or "")
        assert not (Path(outside) / "escape.txt").exists()


def test_symlinked_parent_cannot_escape_the_home_tree() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        linked_parent = Path(home) / "linked"
        linked_parent.symlink_to(Path(outside), target_is_directory=True)
        integration = MacOSFileCreationIntegration(
            platform_name="Darwin", home_root=Path(home)
        )

        result = integration.execute(
            _approved(
                MacOSFileCreationIntegration.CREATE_FILE,
                linked_parent / "escape.txt",
            )
        )

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not (Path(outside) / "escape.txt").exists()


def test_creation_never_runs_on_another_platform() -> None:
    with TemporaryDirectory() as directory:
        target = Path(directory) / "note.txt"
        called = False

        def creator(_: str, __: Path) -> None:
            nonlocal called
            called = True

        result = MacOSFileCreationIntegration(
            creator=creator,
            platform_name="Windows",
            home_root=Path(directory),
        ).execute(_approved(MacOSFileCreationIntegration.CREATE_FILE, target))

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert called is False


def test_skill_runs_through_medium_policy_active_owner_and_one_use_execution() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        target = root / "Created"
        skill = MacOSFileCreationSkill()

        decision = skill.propose(
            core,
            MacOSFileCreationRequest(MacOSFileCreationAction.CREATE_FOLDER, str(target)),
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
            MacOSFileCreationIntegration(platform_name="Darwin", home_root=root),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert target.is_dir()
        retry, retry_execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileCreationIntegration(platform_name="Darwin", home_root=root),
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None
        core.stop()


def test_text_file_content_stays_out_of_decision_and_execution_audit() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        target = root / "private-note.txt"
        text = "Személyes, auditba nem kerülő szöveg."
        skill = MacOSFileCreationSkill()

        decision = skill.propose(
            core,
            MacOSFileCreationRequest(
                MacOSFileCreationAction.CREATE_TEXT_FILE,
                str(target),
                text=text,
            ),
            authentication,
        )
        assert text not in repr(decision)
        assert decision.action_proposal is not None
        assert set(decision.action_proposal.parameters) == {
            "target_path", "payload_id", "payload_sha256", "payload_bytes"
        }
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.approved_action is not None

        _, execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileCreationIntegration(platform_name="Darwin", home_root=root),
        )

        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert target.read_text(encoding="utf-8") == text
        assert text not in repr(execution)
        assert text not in repr(core.action_executions)
        core.stop()


def test_text_creation_rejects_payload_tampering_before_file_write() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        target = root / "note.txt"
        action = _approved(MacOSFileCreationIntegration.CREATE_TEXT_FILE, target)
        parameters = dict(action.parameters)
        parameters.update({"payload_sha256": "0" * 64, "payload_bytes": "5"})
        tampered = ApprovedAction(
            action.id, action.decision_id, action.request_id, action.action,
            action.capability, action.approval_id, action.issued_at, action.expires_at,
            parameters,
        )

        result = MacOSFileCreationIntegration(
            platform_name="Darwin", home_root=root
        ).execute(tampered, text="hello")

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not target.exists()
