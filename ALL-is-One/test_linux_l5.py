from __future__ import annotations

from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import errno
import json
import os
import pytest
import Integrations.linux.file_operations_integration as linux_file_module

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


def test_copy_regular_file_is_descriptor_bound_and_directory_scope_is_closed() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "source.txt"; source.write_text("a")
        target = home / "copy.txt"; params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        assert integration.execute(_action("linux.files.copy", params)).status is ActionExecutionStatus.SUCCESS
        assert target.read_text() == "a"
        folder = home / "folder"; folder.mkdir()
        try: LinuxFileOperationsIntegration.manifest(folder)
        except ValueError: pass
        else: raise AssertionError("Unproven directory-tree copy scope was accepted.")


def test_move_is_exact_no_clobber_and_rejects_changed_source() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "move.txt"; source.write_text("before"); target = home / "moved.txt"; params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        source.write_text("after")
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        result = integration.execute(_action("linux.files.move", params))
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and source.exists() and not target.exists()
        params.update(_manifest(source)); assert integration.execute(_action("linux.files.move", params)).status is ActionExecutionStatus.SUCCESS
        assert target.read_text() == "after" and not source.exists()


def test_move_target_collision_is_atomic_noreplace() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "source"; target = home / "target"; source.write_text("source"); params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}; target.write_text("racing target")
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home).execute(_action("linux.files.move", params))
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and result.reason == "target_exists"
        assert source.read_text() == "source" and target.read_text() == "racing target"


def test_replaced_target_ancestor_symlink_fails_without_external_copy() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); home = root / "home"; home.mkdir(); source = home / "source"; source.write_text("secret"); reviewed_parent = home / "reviewed"; reviewed_parent.mkdir(); target = reviewed_parent / "copy"; params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        external = root / "external"; external.mkdir(); reviewed_parent.rmdir(); reviewed_parent.symlink_to(external, target_is_directory=True)
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home).execute(_action("linux.files.copy", params))
        assert result.status is not ActionExecutionStatus.SUCCESS and not (external / "copy").exists()


def test_replaced_source_final_symlink_never_reads_external_content() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); home = root / "home"; home.mkdir(); source = home / "source"; source.write_text("reviewed"); target = home / "copy"; params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        external = root / "secret"; external.write_text("external secret"); source.unlink(); source.symlink_to(external)
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home).execute(_action("linux.files.copy", params))
        assert result.status is not ActionExecutionStatus.SUCCESS and not target.exists()


def test_replace_text_keeps_exact_recovery_and_rejects_stale_hash() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); recovery_root = home / ".all-is-one" / "recovery" / "file-edits"; target = home / "note.txt"; target.write_text("old")
        recovery = recovery_root / "e-note.txt"; replacement = "new".encode(); params = {"target_path": str(target), "recovery_path": str(recovery), "original_sha256": sha256(b"old").hexdigest(), "original_bytes": "3", "payload_id": "p", "payload_sha256": sha256(replacement).hexdigest(), "payload_bytes": "3"}
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, recovery_root=recovery_root)
        action = _action("linux.files.replace_text", params)
        assert integration.execute(action, text="new").status is ActionExecutionStatus.SUCCESS
        assert target.read_text() == "new" and recovery.read_text() == "old"
        emergency = recovery_root / integration._emergency_recovery_leaf(action)
        assert emergency.read_text() == "old" and emergency.stat().st_ino == recovery.stat().st_ino


def test_edit_recovery_collision_rolls_back_exact_original() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); recovery_root = home / ".all-is-one" / "recovery" / "file-edits"; recovery_root.mkdir(parents=True); os.chmod(recovery_root, 0o700); recovery = recovery_root / "collision"; recovery.write_text("keep"); target = home / "note"; target.write_text("old"); replacement = b"new"
        params = {"target_path": str(target), "recovery_path": str(recovery), "original_sha256": sha256(b"old").hexdigest(), "original_bytes": "3", "payload_id": "p", "payload_sha256": sha256(replacement).hexdigest(), "payload_bytes": "3"}
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, recovery_root=recovery_root).execute(_action("linux.files.replace_text", params), text="new")
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and target.read_text() == "old" and recovery.read_text() == "keep"


def test_trash_restore_requires_all_is_one_evidence_and_never_deletes_permanently() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "trash.txt"; source.write_text("keep"); evidence_root = home / ".all-is-one" / "disposals"; evidence_id = "a" * 32; trash = home / ".local" / "share" / "Trash" / "files" / f"{evidence_id}-trash.txt"
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, evidence_root=evidence_root)
        trash_action = _action("linux.files.trash", {"target_path": str(source), "trash_path": str(trash), "evidence_id": evidence_id, **_manifest(source)})
        assert integration.execute(trash_action).status is ActionExecutionStatus.SUCCESS
        evidence_file = evidence_root / f"{evidence_id}.json"; evidence = json.loads(evidence_file.read_text())
        assert trash.read_text() == "keep" and not source.exists() and evidence["approved_action_id"] == trash_action.id
        restore_parameters = {"trash_path": str(trash), "restore_path": str(source), "evidence_id": evidence_id, "disposal_action_id": evidence["approved_action_id"], "source_manifest_sha256": evidence["manifest_sha256"], "source_item_count": str(evidence["item_count"]), "source_bytes": str(evidence["byte_count"]), "trashinfo_sha256": evidence["trashinfo_sha256"]}
        restore_action = _action("linux.files.restore_from_trash", restore_parameters)
        assert integration.execute(restore_action).status is ActionExecutionStatus.SUCCESS
        consumed = json.loads(evidence_file.read_text())
        assert source.read_text() == "keep" and not trash.exists() and consumed["state"] == "consumed"
        assert consumed["consumed_by_action_id"] == restore_action.id
        assert integration.execute(restore_action).status is ActionExecutionStatus.NOT_EXECUTABLE


def test_forged_disposal_evidence_and_trashinfo_fail_closed() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "x"; source.write_text("keep"); evidence_id = "b" * 32; trash = home / ".local/share/Trash/files" / f"{evidence_id}-x"; evidence_root = home / ".all-is-one/disposals"; integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, evidence_root=evidence_root)
        trash_action = _action("linux.files.trash", {"target_path": str(source), "trash_path": str(trash), "evidence_id": evidence_id, **_manifest(source)}); assert integration.execute(trash_action).status is ActionExecutionStatus.SUCCESS
        evidence_file = evidence_root / f"{evidence_id}.json"; evidence = json.loads(evidence_file.read_text()); evidence["approved_action_id"] = "forged"; evidence_file.write_text(json.dumps(evidence, sort_keys=True, separators=(",", ":"))); os.chmod(evidence_file, 0o600)
        params = {"trash_path": str(trash), "restore_path": str(source), "evidence_id": evidence_id, "disposal_action_id": trash_action.id, "source_manifest_sha256": evidence["manifest_sha256"], "source_item_count": str(evidence["item_count"]), "source_bytes": str(evidence["byte_count"]), "trashinfo_sha256": evidence["trashinfo_sha256"]}
        assert integration.execute(_action("linux.files.restore_from_trash", params)).status is ActionExecutionStatus.NOT_EXECUTABLE and trash.exists()


def test_forged_trashinfo_and_evidence_collision_fail_closed_with_rollback() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); evidence_root = home / ".all-is-one/disposals"; integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, evidence_root=evidence_root)
        source = home / "x"; source.write_text("keep"); evidence_id = "c" * 32; trash = home / ".local/share/Trash/files" / f"{evidence_id}-x"; trash_action = _action("linux.files.trash", {"target_path": str(source), "trash_path": str(trash), "evidence_id": evidence_id, **_manifest(source)}); assert integration.execute(trash_action).status is ActionExecutionStatus.SUCCESS
        evidence = json.loads((evidence_root / f"{evidence_id}.json").read_text()); info = home / ".local/share/Trash/info" / f"{trash.name}.trashinfo"; info.write_text("[Trash Info]\nPath=/forged\nDeletionDate=2026-01-01T00:00:00\n")
        restore = {"trash_path": str(trash), "restore_path": str(source), "evidence_id": evidence_id, "disposal_action_id": evidence["approved_action_id"], "source_manifest_sha256": evidence["manifest_sha256"], "source_item_count": str(evidence["item_count"]), "source_bytes": str(evidence["byte_count"]), "trashinfo_sha256": evidence["trashinfo_sha256"]}
        assert integration.execute(_action("linux.files.restore_from_trash", restore)).status is ActionExecutionStatus.NOT_EXECUTABLE and trash.exists()

        source2 = home / "y"; source2.write_text("stay"); evidence_id2 = "d" * 32; evidence_root.mkdir(mode=0o700, parents=True, exist_ok=True); os.chmod(evidence_root, 0o700); collision = evidence_root / f"{evidence_id2}.json"; collision.write_text("reserved"); os.chmod(collision, 0o600); trash2 = home / ".local/share/Trash/files" / f"{evidence_id2}-y"
        action2 = _action("linux.files.trash", {"target_path": str(source2), "trash_path": str(trash2), "evidence_id": evidence_id2, **_manifest(source2)})
        assert integration.execute(action2).status is ActionExecutionStatus.NOT_EXECUTABLE and source2.read_text() == "stay" and not trash2.exists()
        assert (home / ".local/share/Trash/info" / f"{trash2.name}.trashinfo").exists()


def test_cross_mount_move_is_fail_closed() -> None:
    if not Path("/dev/shm").is_dir() or Path("/tmp").stat().st_dev == Path("/dev/shm").stat().st_dev: pytest.skip("No distinct temporary mount available")
    source = Path("/tmp") / f"allisone-l5r-{os.getpid()}"; target = Path("/dev/shm") / source.name
    source.write_text("x")
    try:
        params = {"source_path": str(source), "target_path": str(target), **_manifest(source)}
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=Path("/")).execute(_action("linux.files.move", params))
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and source.exists() and not target.exists()
    finally:
        source.unlink(missing_ok=True); target.unlink(missing_ok=True)


def test_private_state_creation_rejects_symlink_ancestor_without_external_write() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); home = root / "home"; home.mkdir(); external = root / "external"; external.mkdir(); (home / ".all-is-one").symlink_to(external, target_is_directory=True)
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home)
        try: integration._ensure_private_dirs()
        except (OSError, ValueError): pass
        else: raise AssertionError("Symlinked private-state ancestor was accepted.")
        assert tuple(external.iterdir()) == ()


def test_descriptor_read_stops_when_file_grows_after_initial_bound_check(monkeypatch: pytest.MonkeyPatch) -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "growing"; path.write_bytes(b"a" * 1_048_576); descriptor = os.open(path, os.O_RDONLY); real_read = os.read; triggered = False
        def growing_read(fd: int, amount: int) -> bytes:
            nonlocal triggered
            chunk = real_read(fd, amount)
            if not triggered:
                triggered = True
                with path.open("ab") as stream: stream.write(b"b")
            return chunk
        monkeypatch.setattr(linux_file_module.os, "read", growing_read)
        try:
            with pytest.raises(ValueError, match="descriptor_read_exceeds_bound"):
                LinuxFileOperationsIntegration._read_fd(descriptor, 1_048_576)
        finally: os.close(descriptor)


def test_proposal_side_recoverable_edit_read_is_bounded() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "large"; path.write_bytes(b"x" * (16 * 1_048_576 + 1))
        with pytest.raises(ValueError, match="16 MiB"):
            LinuxFileOperationsSkill._bounded_read(path, 16 * 1_048_576)


def test_trash_source_name_swap_is_detected_and_failed_evidence_is_retained() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "source"; source.write_text("reviewed"); evidence_id = "e" * 32; trash = home / ".local/share/Trash/files" / f"{evidence_id}-source"; action = _action("linux.files.trash", {"target_path": str(source), "trash_path": str(trash), "evidence_id": evidence_id, **_manifest(source)})
        def race(point: str, context: dict[str, object]) -> None:
            if point != "trash_before_rename": return
            parent = int(context["source_parent"]); leaf = str(context["source_leaf"]); os.rename(leaf, "hidden-reviewed", src_dir_fd=parent, dst_dir_fd=parent); fd = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600, dir_fd=parent); os.write(fd, b"attacker"); os.close(fd)
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, race_hook=race).execute(action)
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and source.read_text() == "reviewed"
        evidence_file = home / ".all-is-one/disposals" / f"{evidence_id}.json"
        assert json.loads(evidence_file.read_text())["state"] == "failed"
        assert (home / ".local/share/Trash/info" / f"{trash.name}.trashinfo").exists()


@pytest.mark.parametrize("race_point", ["replace_after_exchange", "replace_after_recovery"])
def test_replace_race_unlinks_original_name_but_retains_exact_inode_in_private_recovery(race_point: str) -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); target = home / "note"; target.write_text("old"); original_inode = target.stat().st_ino; recovery_root = home / ".all-is-one/recovery/file-edits"; recovery = recovery_root / "recovery"; replacement = b"new"; action = _action("linux.files.replace_text", {"target_path": str(target), "recovery_path": str(recovery), "original_sha256": sha256(b"old").hexdigest(), "original_bytes": "3", "payload_id": "p", "payload_sha256": sha256(replacement).hexdigest(), "payload_bytes": "3"})
        def race(point: str, context: dict[str, object]) -> None:
            if point != race_point: return
            if point == "replace_after_exchange": parent = int(context["target_parent"]); leaf = str(context["temporary"])
            else: parent = int(context["recovery_parent"]); leaf = str(context["recovery_leaf"])
            stolen = f"stolen-{point}"
            os.rename(leaf, stolen, src_dir_fd=parent, dst_dir_fd=parent)
            os.unlink(stolen, dir_fd=parent)
            fd = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600, dir_fd=parent); os.write(fd, b"forged"); os.close(fd)
        integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, recovery_root=recovery_root, race_hook=race)
        result = integration.execute(action, text="new")
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and target.read_text() == "new"
        forged = home / f".note.all-is-one-{action.id}.tmp" if race_point == "replace_after_exchange" else recovery
        assert forged.read_text() == "forged"
        durable = recovery if race_point == "replace_after_exchange" else recovery_root / integration._emergency_recovery_leaf(action)
        assert durable.read_text() == "old" and durable.stat().st_ino == original_inode
        assert result.reason == ("edit_recovery_retained:reviewed_recovery" if race_point == "replace_after_exchange" else f"edit_recovery_retained:emergency:{durable.name}")


def test_restore_target_swap_relinks_exact_trash_inode_and_keeps_evidence() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "x"; source.write_text("keep"); evidence_id = "f" * 32; trash = home / ".local/share/Trash/files" / f"{evidence_id}-x"; integration = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home); trash_action = _action("linux.files.trash", {"target_path": str(source), "trash_path": str(trash), "evidence_id": evidence_id, **_manifest(source)}); assert integration.execute(trash_action).status is ActionExecutionStatus.SUCCESS
        evidence_file = home / ".all-is-one/disposals" / f"{evidence_id}.json"; evidence = json.loads(evidence_file.read_text()); params = {"trash_path": str(trash), "restore_path": str(source), "evidence_id": evidence_id, "disposal_action_id": evidence["approved_action_id"], "source_manifest_sha256": evidence["manifest_sha256"], "source_item_count": str(evidence["item_count"]), "source_bytes": str(evidence["byte_count"]), "trashinfo_sha256": evidence["trashinfo_sha256"]}
        def race(point: str, context: dict[str, object]) -> None:
            if point != "restore_after_rename": return
            parent = int(context["restore_parent"]); leaf = str(context["restore_leaf"]); os.rename(leaf, "hidden-restored", src_dir_fd=parent, dst_dir_fd=parent); fd = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600, dir_fd=parent); os.write(fd, b"forged"); os.close(fd)
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, race_hook=race).execute(_action("linux.files.restore_from_trash", params))
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE and trash.read_text() == "keep" and evidence_file.exists()


def test_copy_target_swap_never_unlinks_foreign_inode() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "source"; source.write_text("reviewed"); target = home / "target"; action = _action("linux.files.copy", {"source_path": str(source), "target_path": str(target), **_manifest(source)})
        def race(point: str, context: dict[str, object]) -> None:
            if point != "copy_after_write": return
            parent = int(context["target_parent"]); leaf = str(context["target_leaf"]); os.rename(leaf, "hidden-copy-owned", src_dir_fd=parent, dst_dir_fd=parent); descriptor = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600, dir_fd=parent); os.write(descriptor, b"foreign"); os.close(descriptor)
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, race_hook=race).execute(action)
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert source.read_text() == "reviewed" and target.read_text() == "foreign"
        assert (home / "hidden-copy-owned").read_text() == "reviewed"


def test_write_error_cleanup_never_unlinks_swapped_foreign_inode() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); target = home / "target"; action = _action("linux.files.create_file", {"target_path": str(target)})
        def race(point: str, context: dict[str, object]) -> None:
            if point != "write_after_open": return
            parent = int(context["parent"]); leaf = str(context["leaf"])
            os.rename(leaf, "hidden-action-owned", src_dir_fd=parent, dst_dir_fd=parent)
            descriptor = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600, dir_fd=parent)
            os.write(descriptor, b"foreign"); os.close(descriptor)
            raise OSError(errno.EIO, "injected write failure")
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, race_hook=race).execute(action)
        assert result.status is ActionExecutionStatus.FAILED
        assert target.read_text() == "foreign" and (home / "hidden-action-owned").exists()


def test_move_target_swap_restores_exact_source_and_leaves_foreign_target() -> None:
    with TemporaryDirectory() as directory:
        home = Path(directory); source = home / "source"; source.write_text("reviewed"); original_inode = source.stat().st_ino; target = home / "target"; action = _action("linux.files.move", {"source_path": str(source), "target_path": str(target), **_manifest(source)})
        def race(point: str, context: dict[str, object]) -> None:
            if point != "move_after_rename": return
            parent = int(context["target_parent"]); leaf = str(context["target_leaf"]); os.rename(leaf, "hidden-moved-original", src_dir_fd=parent, dst_dir_fd=parent); descriptor = os.open(leaf, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600, dir_fd=parent); os.write(descriptor, b"foreign"); os.close(descriptor)
        result = LinuxFileOperationsIntegration(platform_name="Linux", home_root=home, race_hook=race).execute(action)
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert source.read_text() == "reviewed" and source.stat().st_ino == original_inode
        assert target.read_text() == "foreign" and (home / "hidden-moved-original").stat().st_ino == original_inode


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
