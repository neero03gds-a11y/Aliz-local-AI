from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import os
import unicodedata

from Core.action_authorization import ActionAuthorizationStatus, ApprovedAction
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Core.file_disposal_evidence import (
    FileDisposalEvidenceRegistry, FileDisposalEvidenceStatus,
)
from Core.integration_catalog import IntegrationCatalog
from Core.operation_contract import OperationContractCatalog, OperationKind, OperationRequest
from Integrations.windows.file_disposition_integration import WindowsFileDispositionIntegration
from Skills.windows_file_disposition import (
    WindowsFileDispositionAction, WindowsFileDispositionRequest, WindowsFileDispositionSkill,
)
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(action: str, parameters: dict[str, str]) -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction("w5", "decision", "request", action, "filesystem", "approval",
                          now, now + timedelta(minutes=5), parameters)


def _metadata(path: Path, original: Path) -> None:
    encoded = (str(original) + "\0").encode("utf-16-le")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((2).to_bytes(8, "little") + (0).to_bytes(8, "little")
                     + (0).to_bytes(8, "little") + (len(encoded) // 2).to_bytes(4, "little")
                     + encoded)


class FakeRecycler:
    def __init__(self, recycle: Path) -> None:
        self.recycle = recycle
        self.counter = 0

    def __call__(self, target: Path) -> tuple[Path, Path]:
        self.counter += 1
        suffix = f"{self.counter:06d}"
        content = self.recycle / f"$R{suffix}"
        metadata = self.recycle / f"$I{suffix}"
        self.recycle.mkdir(parents=True, exist_ok=True)
        os.rename(target, content)
        _metadata(metadata, target)
        return content, metadata


def test_windows_disposal_contracts_and_catalog_are_recoverable_only() -> None:
    catalog = OperationContractCatalog()
    recycle, capability = catalog.resolve(OperationRequest(
        "windows.files.recycle", "test", {"target_path": "C:\\Users\\test\\note.txt"}
    ))
    restore, restore_capability = catalog.resolve(OperationRequest(
        "windows.files.restore_from_recycle_bin", "test", {
            "evidence_id": "e", "original_path": "C:\\Users\\test\\note.txt",
            "recycled_content_path": "C:\\$Recycle.Bin\\sid\\$R1",
            "recycled_metadata_path": "C:\\$Recycle.Bin\\sid\\$I1",
        }
    ))
    assert recycle.kind is OperationKind.TRASH and capability == "filesystem"
    assert restore.kind is OperationKind.RESTORE and restore_capability == "filesystem"
    assert IntegrationCatalog().supports("windows.file_disposition", "windows.files.recycle")
    assert not IntegrationCatalog().supports("windows.file_disposition", "windows.files.delete")


def test_hungarian_utf8_name_and_content_recycle_restore_round_trip() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        recycle = root.parent / (root.name + "-recycle")
        target = root / "Árvíztűrő tükörfúrógép — Ő, Ű.txt"
        text = "Árvíztűrő tükörfúrógép — ő, ű, Í, Ó, Ő, Ú, Ű"
        target.write_text(text, encoding="utf-8")
        registry = FileDisposalEvidenceRegistry()
        recycler = FakeRecycler(recycle)
        integration = WindowsFileDispositionIntegration(
            evidence=registry, recycler=recycler, platform_name="Windows", home_root=root
        )
        action = _approved("windows.files.recycle", {
            "target_path": str(target),
            "target_sha256": __import__("hashlib").sha256(target.read_bytes()).hexdigest(),
            "target_bytes": str(len(target.read_bytes())),
        })
        assert integration.execute(action, owner_id="owner").status is ActionExecutionStatus.SUCCESS
        evidence = registry.preview(integration.last_evidence_id, owner_id="owner")
        restore = _approved("windows.files.restore_from_recycle_bin", dict(evidence.parameters()))
        status, _ = registry.consume(evidence.id, owner_id="owner", original_path=str(target))
        assert status is FileDisposalEvidenceStatus.CONSUMABLE
        assert integration.execute(restore, owner_id="owner").status is ActionExecutionStatus.SUCCESS
        assert target.read_bytes() == text.encode("utf-8")


def test_recycle_fails_closed_for_changed_missing_escape_and_reparse(monkeypatch) -> None:
    with TemporaryDirectory() as home, TemporaryDirectory() as outside:
        root = Path(home)
        target = root / "note.txt"
        target.write_bytes(b"changed")
        registry = FileDisposalEvidenceRegistry()
        integration = WindowsFileDispositionIntegration(
            evidence=registry, recycler=FakeRecycler(root.parent / "recycle"),
            platform_name="Windows", home_root=root,
        )
        changed = _approved("windows.files.recycle", {
            "target_path": str(target), "target_sha256": "0" * 64, "target_bytes": "7"
        })
        assert integration.execute(changed, owner_id="owner").status is ActionExecutionStatus.NOT_EXECUTABLE
        missing = _approved("windows.files.recycle", {"target_path": str(root / "missing")})
        assert integration.execute(missing, owner_id="owner").status is ActionExecutionStatus.NOT_EXECUTABLE
        escaped = Path(outside) / "outside.txt"
        escaped.write_bytes(b"x")
        escape = _approved("windows.files.recycle", {
            "target_path": str(escaped),
            "target_sha256": __import__("hashlib").sha256(b"x").hexdigest(), "target_bytes": "1",
        })
        assert integration.execute(escape, owner_id="owner").status is ActionExecutionStatus.NOT_EXECUTABLE
        original_lstat = Path.lstat
        monkeypatch.setattr(Path, "lstat", lambda path: SimpleNamespace(st_file_attributes=0x400)
                            if path == root else original_lstat(path))
        try:
            integration._reject_reparse_chain(root)
        except ValueError as error:
            assert "reparse point" in str(error)
        else:
            raise AssertionError("A reparse point was accepted.")


def test_restore_rejects_owner_mismatch_replay_collision_and_unicode_near_match() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        registry = FileDisposalEvidenceRegistry()
        original = root / "Őr.txt"
        content, metadata = root.parent / "$R1", root.parent / "$I1"
        content.write_bytes(b"x")
        _metadata(metadata, original)
        evidence = registry.issue(owner_id="owner", original_path=original,
                                  recycled_content_path=content, recycled_metadata_path=metadata)
        try:
            registry.preview(evidence.id, owner_id="other")
        except ValueError as error:
            assert "another owner" in str(error)
        else:
            raise AssertionError("Owner mismatch was accepted.")
        nfd = root / unicodedata.normalize("NFD", original.name)
        nfd.write_bytes(b"occupied")
        integration = WindowsFileDispositionIntegration(
            evidence=registry, platform_name="Windows", home_root=root
        )
        restore = _approved("windows.files.restore_from_recycle_bin", dict(evidence.parameters()))
        assert integration.execute(restore, owner_id="owner").status is ActionExecutionStatus.NOT_EXECUTABLE
        status, _ = registry.consume(evidence.id, owner_id="owner", original_path=str(original))
        assert integration.execute(restore, owner_id="owner").status is ActionExecutionStatus.NOT_EXECUTABLE
        replay, _ = registry.consume(evidence.id, owner_id="owner", original_path=str(original))
        assert status is FileDisposalEvidenceStatus.CONSUMABLE
        assert replay is FileDisposalEvidenceStatus.ALREADY_CONSUMED


def test_skill_uses_shared_policy_action_replay_and_payload_free_audit() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        target = root / "jegyzet.txt"
        target.write_text("őrzött tartalom", encoding="utf-8")
        registry = FileDisposalEvidenceRegistry()
        skill = WindowsFileDispositionSkill(registry)
        core, authentication = _active_owner_core(directory)
        decision = skill.propose(core, WindowsFileDispositionRequest(
            WindowsFileDispositionAction.RECYCLE, target_path=str(target)
        ), authentication)
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements.level is PolicyLevel.MEDIUM
        issued = core.authorize_active_owner_session_action(decision.id)
        integration = WindowsFileDispositionIntegration(
            evidence=registry, recycler=FakeRecycler(root.parent / (root.name + "-recycle-skill")),
            platform_name="Windows", home_root=root,
        )
        consumed, execution = skill.execute(core, issued.approved_action.id, integration, authentication)
        replay, no_execution = skill.execute(core, issued.approved_action.id, integration, authentication)
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution.status is ActionExecutionStatus.SUCCESS
        assert replay.status is ActionAuthorizationStatus.ALREADY_CONSUMED and no_execution is None
        assert "őrzött tartalom" not in repr(decision)
        assert "őrzött tartalom" not in repr(core.action_executions)
        core.stop()
