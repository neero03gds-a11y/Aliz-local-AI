from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import platform
import unicodedata

import pytest

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.windows.file_editing_integration import WindowsFileEditingIntegration
from Integrations.windows.file_movement_integration import WindowsFileMovementIntegration
from Skills.windows_file_editing import WindowsFileEditingRequest, WindowsFileEditingSkill
from Skills.windows_file_movement import WindowsFileMovementRequest, WindowsFileMovementSkill
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(action: str, parameters: dict[str, str]) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction("w4", "d", "r", action, "filesystem", "a", now,
                          now + timedelta(minutes=5), parameters)


def _move(source: Path, target: Path, content: bytes | None = None) -> ApprovedAction:
    parameters = {"source_path": str(source), "target_path": str(target)}
    if content is not None:
        parameters.update(source_sha256=sha256(content).hexdigest(), source_bytes=str(len(content)))
    return _approved(WindowsFileMovementIntegration.MOVE, parameters)


def _edit(target: Path, recovery: Path, original: bytes, text: str) -> ApprovedAction:
    payload = text.encode("utf-8")
    return _approved(WindowsFileEditingIntegration.REPLACE_TEXT, {
        "target_path": str(target), "recovery_path": str(recovery),
        "original_sha256": sha256(original).hexdigest(), "original_bytes": str(len(original)),
        "payload_id": "payload", "payload_sha256": sha256(payload).hexdigest(),
        "payload_bytes": str(len(payload)),
    })


def test_windows_move_accented_file_and_folder_names() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        integration = WindowsFileMovementIntegration(platform_name="Windows", home_root=root)
        source, target = root / "árvíztűrő.txt", root / "tükörfúrógép.txt"
        content = "ő, ű, Í, Ó, Ő, Ú, Ű".encode("utf-8")
        source.write_bytes(content)
        assert integration.execute(_move(source, target, content)).status is ActionExecutionStatus.SUCCESS
        assert target.read_bytes() == content
        source_dir, target_dir = root / "Mappa ő", root / "Mappa ű"
        source_dir.mkdir()
        assert integration.execute(_move(source_dir, target_dir)).status is ActionExecutionStatus.SUCCESS
        assert target_dir.is_dir()


def test_windows_move_fails_closed_for_changes_escape_collision_and_reparse(monkeypatch) -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        root = Path(home)
        integration = WindowsFileMovementIntegration(platform_name="Windows", home_root=root)
        source = root / "source.txt"
        source.write_bytes(b"new")
        assert integration.execute(_move(source, root / "target.txt", b"old")).status is ActionExecutionStatus.NOT_EXECUTABLE
        existing = root / "TARGET.TXT"
        existing.write_bytes(b"keep")
        assert integration.execute(_move(source, root / "target.txt", b"new")).status is ActionExecutionStatus.NOT_EXECUTABLE
        assert existing.read_bytes() == b"keep"
        assert integration.execute(_move(source, Path(outside) / "x", b"new")).status is ActionExecutionStatus.NOT_EXECUTABLE
        original_lstat = Path.lstat
        monkeypatch.setattr(Path, "lstat", lambda path: SimpleNamespace(st_file_attributes=0x400)
                            if path == root else original_lstat(path))
        with pytest.raises(ValueError, match="reparse point"):
            integration._reject_reparse_chain(root)


def test_windows_move_rejects_nfc_nfd_near_match_without_normalizing_names() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        nfc = "Őr.txt"
        nfd = unicodedata.normalize("NFD", nfc)
        assert nfc != nfd
        (root / nfc).write_text("keep", encoding="utf-8")
        source = root / "source.txt"
        source.write_bytes(b"x")
        result = WindowsFileMovementIntegration(platform_name="Windows", home_root=root).execute(
            _move(source, root / nfd, b"x")
        )
        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert source.exists() and (root / nfc).exists()
        if platform.system() != "Darwin":
            assert not (root / nfd).exists()


def test_windows_edit_round_trips_hungarian_utf8_and_preserves_recovery() -> None:
    with TemporaryDirectory() as directory:
        root, recovery_root = Path(directory), Path(directory) / "recovery"
        target, recovery = root / "szöveg.txt", recovery_root / "eredeti.txt"
        original = "Korábbi szöveg — ő, ű".encode("utf-8")
        replacement = "Árvíztűrő tükörfúrógép — ő, ű, Í, Ó, Ő, Ú, Ű"
        target.write_bytes(original)
        result = WindowsFileEditingIntegration(platform_name="Windows", home_root=root,
                                                recovery_root=recovery_root).execute(
            _edit(target, recovery, original, replacement), text=replacement
        )
        assert result.status is ActionExecutionStatus.SUCCESS
        assert target.read_bytes() == replacement.encode("utf-8")
        assert recovery.read_bytes() == original
        assert not list(root.glob(".*.all-is-one-*.tmp"))


def test_windows_edit_rejects_changed_binary_bom_collision_and_escape() -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        root, recovery_root = Path(home), Path(home) / "recovery"
        integration = WindowsFileEditingIntegration(platform_name="Windows", home_root=root,
                                                     recovery_root=recovery_root)
        target, recovery = root / "note.txt", recovery_root / "old.txt"
        target.write_bytes(b"changed")
        assert integration.execute(_edit(target, recovery, b"old", "new"), text="new").status is ActionExecutionStatus.NOT_EXECUTABLE
        for raw in (b"\xff\xfe", b"\xef\xbb\xbftext"):
            target.write_bytes(raw)
            assert integration.execute(_edit(target, recovery, raw, "new"), text="new").status is ActionExecutionStatus.NOT_EXECUTABLE
        target.write_bytes(b"old")
        recovery.parent.mkdir()
        recovery.write_bytes(b"keep")
        assert integration.execute(_edit(target, recovery, b"old", "new"), text="new").status is ActionExecutionStatus.NOT_EXECUTABLE
        assert integration.execute(_edit(target, Path(outside) / "old", b"old", "new"), text="new").status is ActionExecutionStatus.NOT_EXECUTABLE


def test_windows_w4_rejects_oversize_files_before_reading(monkeypatch) -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "large.txt"
        source.write_bytes(b"large")
        move = WindowsFileMovementIntegration(
            platform_name="Windows", home_root=root, max_file_bytes=4
        )
        edit = WindowsFileEditingIntegration(
            platform_name="Windows", home_root=root, recovery_root=root / "recovery",
            max_original_bytes=4,
        )
        monkeypatch.setattr(Path, "read_bytes", lambda _path: (_ for _ in ()).throw(
            AssertionError("oversize file must not be read")
        ))
        assert move.execute(_move(source, root / "moved.txt", b"large")).status is ActionExecutionStatus.NOT_EXECUTABLE
        assert edit.execute(_edit(source, root / "recovery" / "old.txt", b"large", "new"), text="new").status is ActionExecutionStatus.NOT_EXECUTABLE


def test_windows_w4_shared_policy_payload_audit_and_replay_protection() -> None:
    with TemporaryDirectory() as directory:
        root, recovery_root = Path(directory), Path(directory) / "recovery"
        core, authentication = _active_owner_core(directory)
        source, target = root / "move.txt", root / "moved.txt"
        source.write_bytes(b"move")
        move_skill = WindowsFileMovementSkill()
        decision = move_skill.propose(core, WindowsFileMovementRequest(str(source), str(target)), authentication)
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.authorize_active_owner_session_action(decision.id)
        consumed, execution = move_skill.execute(core, issued.approved_action.id,
            WindowsFileMovementIntegration(platform_name="Windows", home_root=root))
        retry, retry_execution = move_skill.execute(core, issued.approved_action.id,
            WindowsFileMovementIntegration(platform_name="Windows", home_root=root))
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution.status is ActionExecutionStatus.SUCCESS
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED and retry_execution is None
        edit_target, secret = root / "edit.txt", "titkos Árvíztűrő tükörfúrógép"
        edit_target.write_bytes(b"old")
        edit_skill = WindowsFileEditingSkill()
        edit_decision = edit_skill.propose(core, WindowsFileEditingRequest(str(edit_target), secret),
                                           authentication, recovery_root=recovery_root)
        assert edit_decision.policy_requirements.level is PolicyLevel.MEDIUM
        assert secret not in repr(edit_decision)
        edit_issued = core.authorize_active_owner_session_action(edit_decision.id)
        _, edit_execution = edit_skill.execute(core, edit_issued.approved_action.id,
            WindowsFileEditingIntegration(platform_name="Windows", home_root=root,
                                          recovery_root=recovery_root))
        replay, no_execution = edit_skill.execute(core, edit_issued.approved_action.id,
            WindowsFileEditingIntegration(platform_name="Windows", home_root=root,
                                          recovery_root=recovery_root))
        assert edit_execution.status is ActionExecutionStatus.SUCCESS
        assert secret not in repr(core.action_executions)
        assert replay.status is ActionAuthorizationStatus.ALREADY_CONSUMED and no_execution is None
        core.stop()
