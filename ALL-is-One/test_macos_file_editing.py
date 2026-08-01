from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.macOS.file_editing_integration import MacOSFileEditingIntegration
from Skills.macos_file_editing import MacOSFileEditingRequest, MacOSFileEditingSkill
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(target: Path, recovery: Path, original: bytes, replacement: str) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    encoded = replacement.encode("utf-8")
    return ApprovedAction(
        "approved-edit", "decision-edit", "request-edit", "macos.files.replace_text",
        "filesystem", "approval-edit", now, now + timedelta(minutes=5),
        {
            "target_path": str(target),
            "recovery_path": str(recovery),
            "original_sha256": sha256(original).hexdigest(),
            "original_bytes": str(len(original)),
            "payload_id": "payload-edit",
            "payload_sha256": sha256(encoded).hexdigest(),
            "payload_bytes": str(len(encoded)),
        },
    )


def test_text_replacement_is_atomic_and_retains_exact_recovery_copy() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        target = root / "note.txt"
        recovery_root = root / "recovery"
        recovery = recovery_root / "note-v1.txt"
        target.write_text("eredeti", encoding="utf-8")
        integration = MacOSFileEditingIntegration(
            platform_name="Darwin", home_root=root, recovery_root=recovery_root
        )

        result = integration.execute(
            _approved(target, recovery, b"eredeti", "új tartalom"), text="új tartalom"
        )

        assert result.status is ActionExecutionStatus.SUCCESS
        assert target.read_text(encoding="utf-8") == "új tartalom"
        assert recovery.read_text(encoding="utf-8") == "eredeti"


def test_edit_is_rejected_if_file_changed_after_review() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        target = root / "note.txt"
        recovery_root = root / "recovery"
        recovery = recovery_root / "note-v1.txt"
        target.write_text("eredeti", encoding="utf-8")
        action = _approved(target, recovery, b"eredeti", "jóváhagyott")
        target.write_text("közben megváltozott", encoding="utf-8")

        result = MacOSFileEditingIntegration(
            platform_name="Darwin", home_root=root, recovery_root=recovery_root
        ).execute(action, text="jóváhagyott")

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert "new proposal" in (result.reason or "")
        assert target.read_text(encoding="utf-8") == "közben megváltozott"
        assert not recovery.exists()


def test_edit_rejects_symlink_and_recovery_escape() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        root = Path(home)
        real = root / "real.txt"
        linked = root / "linked.txt"
        real.write_text("eredeti", encoding="utf-8")
        linked.symlink_to(real)
        recovery_root = root / "recovery"
        action = _approved(linked, Path(outside) / "copy.txt", b"eredeti", "új")

        result = MacOSFileEditingIntegration(
            platform_name="Darwin", home_root=root, recovery_root=recovery_root
        ).execute(action, text="új")

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert real.read_text(encoding="utf-8") == "eredeti"


def test_skill_uses_medium_policy_one_use_payload_and_hides_text_from_audit() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        target = root / "note.txt"
        recovery_root = root / "recovery"
        target.write_text("eredeti", encoding="utf-8")
        replacement = "auditból kizárt új szöveg"
        skill = MacOSFileEditingSkill()

        decision = skill.propose(
            core,
            MacOSFileEditingRequest(str(target), replacement),
            authentication,
            recovery_root=recovery_root,
        )
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        assert replacement not in repr(decision)
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.status is ActionAuthorizationStatus.ISSUED
        assert issued.approved_action is not None

        consumed, execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileEditingIntegration(
                platform_name="Darwin", home_root=root, recovery_root=recovery_root
            ),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert replacement not in repr(execution)
        assert replacement not in repr(core.action_executions)
        assert target.read_text(encoding="utf-8") == replacement
        assert len(tuple(recovery_root.iterdir())) == 1
        retry, retry_execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileEditingIntegration(
                platform_name="Darwin", home_root=root, recovery_root=recovery_root
            ),
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None
        core.stop()
