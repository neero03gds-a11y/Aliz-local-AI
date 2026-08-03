from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.macOS.file_copying_integration import MacOSFileCopyingIntegration
from Skills.macos_file_copying import MacOSFileCopyingRequest, MacOSFileCopyingSkill
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(source: Path, target: Path, content: bytes) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-copy", "decision-copy", "request-copy", "macos.files.copy_file",
        "filesystem", "approval-copy", now, now + timedelta(minutes=5),
        {
            "source_path": str(source),
            "target_path": str(target),
            "source_sha256": sha256(content).hexdigest(),
            "source_bytes": str(len(content)),
        },
    )


def _approved_folder(source: Path, target: Path) -> ApprovedAction:
    evidence = MacOSFileCopyingIntegration.inspect_folder(source)
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-folder-copy", "decision-folder-copy", "request-folder-copy",
        "macos.files.copy_folder", "filesystem", "approval-folder-copy", now,
        now + timedelta(minutes=5),
        {
            "source_path": str(source),
            "target_path": str(target),
            "source_manifest_sha256": evidence.manifest_sha256,
            "source_item_count": str(evidence.item_count),
            "source_bytes": str(evidence.byte_count),
        },
    )


def test_binary_file_is_copied_without_overwrite() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.bin"
        target = root / "target.bin"
        content = b"\x00ALL-is-One\xff"
        source.write_bytes(content)
        integration = MacOSFileCopyingIntegration(platform_name="Darwin", home_root=root)

        result = integration.execute(_approved(source, target, content))

        assert result.status is ActionExecutionStatus.SUCCESS
        assert source.read_bytes() == content
        assert target.read_bytes() == content
        collision = integration.execute(_approved(source, target, content))
        assert collision.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert target.read_bytes() == content


def test_copy_stops_when_source_changed_after_review() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source.txt"
        target = root / "target.txt"
        source.write_text("eredeti", encoding="utf-8")
        action = _approved(source, target, b"eredeti")
        source.write_text("megváltozott", encoding="utf-8")

        result = MacOSFileCopyingIntegration(
            platform_name="Darwin", home_root=root
        ).execute(action)

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not target.exists()


def test_copy_rejects_symlink_and_home_escape() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        root = Path(home)
        real = root / "real.txt"
        linked = root / "linked.txt"
        real.write_text("data", encoding="utf-8")
        linked.symlink_to(real)
        target = Path(outside) / "copy.txt"

        result = MacOSFileCopyingIntegration(
            platform_name="Darwin", home_root=root
        ).execute(_approved(linked, target, b"data"))

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not target.exists()


def test_copy_skill_uses_medium_policy_and_one_use_execution() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        source = root / "source.txt"
        target = root / "copy.txt"
        source.write_text("másolandó", encoding="utf-8")
        skill = MacOSFileCopyingSkill()

        decision = skill.propose(
            core, MacOSFileCopyingRequest(str(source), str(target)), authentication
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
            MacOSFileCopyingIntegration(platform_name="Darwin", home_root=root),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert target.read_text(encoding="utf-8") == "másolandó"
        retry, retry_execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileCopyingIntegration(platform_name="Darwin", home_root=root),
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None
        core.stop()


def test_folder_tree_is_copied_without_overwrite() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source"
        target = root / "target"
        (source / "empty").mkdir(parents=True)
        (source / "nested").mkdir()
        (source / "nested" / "note.txt").write_text("mappa", encoding="utf-8")
        integration = MacOSFileCopyingIntegration(platform_name="Darwin", home_root=root)

        result = integration.execute(_approved_folder(source, target))

        assert result.status is ActionExecutionStatus.SUCCESS
        assert (target / "empty").is_dir()
        assert (target / "nested" / "note.txt").read_text(encoding="utf-8") == "mappa"
        collision = integration.execute(_approved_folder(source, target))
        assert collision.status is ActionExecutionStatus.NOT_EXECUTABLE


def test_folder_copy_rejects_symlink_and_changed_tree() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "source"
        source.mkdir()
        (source / "file.txt").write_text("one", encoding="utf-8")
        action = _approved_folder(source, root / "target")
        (source / "file.txt").write_text("two", encoding="utf-8")
        integration = MacOSFileCopyingIntegration(platform_name="Darwin", home_root=root)

        changed = integration.execute(action)
        assert changed.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert not (root / "target").exists()

        outside = root / "outside.txt"
        outside.write_text("outside", encoding="utf-8")
        (source / "link").symlink_to(outside)
        try:
            MacOSFileCopyingIntegration.inspect_folder(source)
        except ValueError as error:
            assert "symbolic" in str(error)
        else:
            raise AssertionError("A symbolic link entered folder-copy evidence.")


def test_folder_copy_skill_uses_medium_policy_and_one_use_execution() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        core, authentication = _active_owner_core(directory)
        source = root / "source-folder"
        target = root / "copy-folder"
        source.mkdir()
        (source / "note.txt").write_text("másolandó mappa", encoding="utf-8")
        skill = MacOSFileCopyingSkill()

        decision = skill.propose(
            core,
            MacOSFileCopyingRequest(str(source), str(target), copy_folder=True),
            authentication,
        )
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.approved_action is not None
        consumed, execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileCopyingIntegration(platform_name="Darwin", home_root=root),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert (target / "note.txt").read_text(encoding="utf-8") == "másolandó mappa"
        core.stop()
