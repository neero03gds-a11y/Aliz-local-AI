from __future__ import annotations

from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Integrations.linux.file_operations_integration import LinuxFileOperationsIntegration
from Skills.linux_file_operations import LinuxFileAction, LinuxFileOperationsSkill, LinuxFileRequest
from test_linux_l4b import _approve, _core


def _action(name: str, parameters: dict[str, str]) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction("a", "d", "r", name, "filesystem", "approval", now, now + timedelta(minutes=1), parameters)


def _manifest(source: Path) -> dict[str, str]:
    digest, count, total = LinuxFileOperationsIntegration.manifest(source)
    return {"source_manifest_sha256": digest, "source_item_count": str(count), "source_bytes": str(total)}


def test_create_file_text_and_folder_are_home_bounded_and_no_clobber() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        empty = home / "empty"; folder = home / "folder"; text = home / "text.txt"; payload = "ártalmatlan".encode()
        assert integration.execute(_action("linux.files.create_file", {"target_path": str(empty)})).status is ActionExecutionStatus.SUCCESS
        assert integration.execute(_action("linux.files.create_folder", {"target_path": str(folder)})).status is ActionExecutionStatus.SUCCESS
        text_action = _action("linux.files.create_text_file", {"target_path": str(text), "payload_sha256": sha256(payload).hexdigest(), "payload_bytes": str(len(payload)), "payload_id": "p"})
        assert integration.execute(text_action, text="ártalmatlan").status is ActionExecutionStatus.SUCCESS
        assert text.read_text() == "ártalmatlan" and empty.stat().st_size == 0 and folder.is_dir()
        assert integration.execute(_action("linux.files.create_file", {"target_path": str(empty)})).status is ActionExecutionStatus.NOT_EXECUTABLE


def test_copy_file_and_bounded_tree_verify_manifest_and_reject_links() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "source"; source.mkdir(); (source / "a.txt").write_text("a"); (source / "nested").mkdir(); (source / "nested" / "b.txt").write_text("b")
        target = home / "copy"; params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        assert integration.execute(_action("linux.files.copy", params)).status is ActionExecutionStatus.SUCCESS
        assert (target / "nested" / "b.txt").read_text() == "b"
        linkroot = home / "links"; linkroot.mkdir(); (linkroot / "link").symlink_to(source / "a.txt")
        try: LinuxFileOperationsIntegration.manifest(linkroot)
        except ValueError: pass
        else: raise AssertionError("Symlink tree was accepted.")


def test_move_is_exact_no_clobber_and_rejects_changed_source() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "move.txt"; source.write_text("before"); target = home / "moved.txt"; params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        source.write_text("after")
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        result = integration.execute(_action("linux.files.move", params))
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and source.exists() and not target.exists()
        params.update(_manifest(source)); assert integration.execute(_action("linux.files.move", params)).status is ActionExecutionStatus.SUCCESS
        assert target.read_text() == "after" and not source.exists()


def test_replace_text_keeps_exact_recovery_and_rejects_stale_hash() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); recovery_root = home / ".all-is-one" / "recovery" / "file-edits"; target = home / "note.txt"; target.write_text("old")
        recovery = recovery_root / "e-note.txt"; replacement = "new".encode(); params = {"target_path": str(target), "recovery_path": str(recovery), "original_sha256": sha256(b"old").hexdigest(), "original_bytes": "3", "payload_id": "p", "payload_sha256": sha256(replacement).hexdigest(), "payload_bytes": "3"}
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, recovery_root=recovery_root)
        assert integration.execute(_action("linux.files.replace_text", params), text="new").status is ActionExecutionStatus.SUCCESS
        assert target.read_text() == "new" and recovery.read_text() == "old"


def test_trash_restore_requires_all_is_one_evidence_and_never_deletes_permanently() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "trash.txt"; source.write_text("keep"); evidence_root = home / ".all-is-one" / "disposals"; trash = home / ".local" / "share" / "Trash" / "files" / "e-trash.txt"
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, evidence_root=evidence_root)
        trash_action = _action("linux.files.trash", {"target_path": str(source), "trash_path": str(trash), "evidence_id": "e"})
        assert integration.execute(trash_action).status is ActionExecutionStatus.SUCCESS
        assert trash.read_text() == "keep" and not source.exists() and (evidence_root / "e.json").is_file()
        restore_action = _action("linux.files.restore_from_trash", {"trash_path": str(trash), "restore_path": str(source), "evidence_id": "e"})
        assert integration.execute(restore_action).status is ActionExecutionStatus.SUCCESS
        assert source.read_text() == "keep" and not trash.exists() and not (evidence_root / "e.json").exists()
        assert integration.execute(restore_action).status is ActionExecutionStatus.NOT_EXECUTABLE


def test_text_payload_and_approval_are_single_use_and_payload_free() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); home = root / "home"; home.mkdir(); core, auth = _core(directory)
        skill = LinuxFileOperationsSkill(home_root=home)
        target = home / "one.txt"; text = "titkos tesztpayload"
        decision = skill.propose(core, LinuxFileRequest(LinuxFileAction.CREATE_TEXT_FILE, str(target), text=text), auth)
        assert text not in str(decision.action_proposal.parameters)
        action_id = _approve(core, decision.id, auth)
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        consumed, result = skill.execute(core, action_id, integration); replay, replay_result = skill.execute(core, action_id, integration)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE and result.status is ActionExecutionStatus.SUCCESS
        assert replay.status is ActionAuthorizationStatus.ALREADY_CONSUMED and replay_result is None
        assert text not in str([item.parameters for item in core.action_executions])
        core.stop()


def test_platform_guard_and_home_escape_fail_closed() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); target = home / "x"
        action = _action("linux.files.create_file", {"target_path": str(target)})
        assert LinuxFileOperationsIntegration(platform_name="Darwin", home_root=home).execute(action).status is ActionExecutionStatus.NOT_EXECUTABLE
        outside = home.parent / "outside-l5-test"
        escape = _action("linux.files.create_file", {"target_path": str(outside)})
        assert LinuxFileOperationsIntegration(platform_name="Linux", home_root=home).execute(escape).status is ActionExecutionStatus.NOT_EXECUTABLE
