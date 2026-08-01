from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ApprovedAction
from Core.action_authorization import ActionAuthorizationStatus
from Core.action_execution import ActionExecutionStatus
from Core.decision import ApprovalStatus, EvaluationRequest, OperationPolicyEvaluator, PolicyLevel
from Core.integration_catalog import IntegrationCatalog
from Core.operation_contract import OperationContractCatalog, OperationKind, OperationRequest
from Integrations.macOS.file_disposition_integration import MacOSFileDispositionIntegration
from Skills.macos_file_disposition import (
    MacOSFileDispositionAction,
    MacOSFileDispositionRequest,
    MacOSFileDispositionSkill,
)
from test_session_scoped_authorization import _core as _active_owner_core


def _approved(action: str, parameters: dict[str, str], capability: str = "filesystem") -> ApprovedAction:
    now = datetime.now(timezone.utc)
    return ApprovedAction(
        "approved-1", "decision-1", "request-1", action, capability, "approval-1",
        now, now + timedelta(minutes=5), parameters,
    )


def test_trash_and_restore_contracts_are_registered_as_medium_policy() -> None:
    catalog = OperationContractCatalog()
    evaluator = OperationPolicyEvaluator()

    trash, _ = catalog.resolve(
        OperationRequest("macos.files.trash", "test", {"target_path": "/tmp/item"})
    )
    restore, _ = catalog.resolve(
        OperationRequest(
            "macos.files.restore_from_trash",
            "test",
            {"trash_path": "/tmp/.Trash/item", "restore_path": "/tmp/item"},
        )
    )

    assert trash.kind is OperationKind.TRASH
    assert restore.kind is OperationKind.RESTORE
    for contract in (trash, restore):
        result = evaluator.evaluate(
            EvaluationRequest.from_user_request(
                source="test",
                requested_action=contract.action,
                capability=contract.capability,
                operation_kind=contract.kind.value,
            )
        )
        assert result.requirements is not None
        assert result.requirements.level is PolicyLevel.MEDIUM
        assert result.requirements.approval_status is ApprovalStatus.REQUIRED
        assert result.requirements.requires_fresh_authentication is False


def test_integration_catalog_declares_recoverable_file_disposition() -> None:
    catalog = IntegrationCatalog()

    assert catalog.supports("macos.file_disposition", "macos.files.trash")
    assert catalog.supports("macos.file_disposition", "macos.files.restore_from_trash")
    assert not catalog.supports("macos.file_disposition", "macos.files.delete_permanently")


def test_trash_uses_fixed_finder_script_with_exact_approved_path() -> None:
    with TemporaryDirectory() as directory:
        target = Path(directory) / "notes.txt"
        target.touch()
        commands: list[tuple[str, ...]] = []
        integration = MacOSFileDispositionIntegration(
            runner=commands.append,
            platform_name="Darwin",
            trash_root=Path(directory) / ".Trash",
        )

        result = integration.execute(
            _approved("macos.files.trash", {"target_path": str(target)})
        )

        assert result.status is ActionExecutionStatus.SUCCESS
        assert len(commands) == 1
        assert commands[0][:2] == ("/usr/bin/osascript", "-e")
        assert commands[0][-2:] == ("--", str(target.resolve()))


def test_restore_accepts_only_an_item_inside_trash_and_cannot_rename_it() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        trash_root = root / ".Trash"
        destination = root / "Documents"
        trash_root.mkdir()
        destination.mkdir()
        trashed = trash_root / "notes.txt"
        trashed.touch()
        commands: list[tuple[str, ...]] = []
        integration = MacOSFileDispositionIntegration(
            runner=commands.append, platform_name="Darwin", trash_root=trash_root
        )

        result = integration.execute(
            _approved(
                "macos.files.restore_from_trash",
                {
                    "trash_path": str(trashed),
                    "restore_path": str(destination / "notes.txt"),
                },
            )
        )

        assert result.status is ActionExecutionStatus.SUCCESS
        assert commands[0][-3:] == ("--", str(trashed.resolve()), str(destination))

        renamed = integration.execute(
            _approved(
                "macos.files.restore_from_trash",
                {
                    "trash_path": str(trashed),
                    "restore_path": str(destination / "renamed.txt"),
                },
            )
        )
        assert renamed.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert "cannot rename" in (renamed.reason or "")


def test_restore_rejects_sources_outside_the_current_users_trash() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        trash_root = root / ".Trash"
        trash_root.mkdir()
        outside = root / "outside.txt"
        outside.touch()
        destination = root / "restored.txt"
        integration = MacOSFileDispositionIntegration(
            runner=lambda _: None, platform_name="Darwin", trash_root=trash_root
        )

        result = integration.execute(
            _approved(
                "macos.files.restore_from_trash",
                {"trash_path": str(outside), "restore_path": str(destination)},
            )
        )

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert "inside" in (result.reason or "")


def test_file_disposition_never_runs_on_another_platform() -> None:
    with TemporaryDirectory() as directory:
        target = Path(directory) / "notes.txt"
        target.touch()
        called = False

        def runner(_: tuple[str, ...]) -> None:
            nonlocal called
            called = True

        result = MacOSFileDispositionIntegration(
            runner=runner, platform_name="Windows"
        ).execute(_approved("macos.files.trash", {"target_path": str(target)}))

        assert result.status is ActionExecutionStatus.NOT_EXECUTABLE
        assert called is False


def test_skill_uses_the_normal_core_approval_and_execution_evidence_chain() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        target = root / "notes.txt"
        target.touch()
        core, authentication = _active_owner_core(directory)
        skill = MacOSFileDispositionSkill()

        decision = skill.propose(
            core,
            MacOSFileDispositionRequest(
                MacOSFileDispositionAction.TRASH,
                target_path=str(target),
            ),
            authentication,
        )
        issued = core.authorize_active_owner_session_action(decision.id)
        assert issued.status is ActionAuthorizationStatus.ISSUED
        assert issued.approved_action is not None
        commands: list[tuple[str, ...]] = []

        consumed, execution = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFileDispositionIntegration(
                runner=commands.append,
                platform_name="Darwin",
                trash_root=root / ".Trash",
            ),
        )

        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert execution.parameters == {"target_path": str(target.resolve())}
        assert core.action_executions[-1] == execution
        assert commands[0][-1] == str(target.resolve())
        core.stop()


def test_skill_rejects_missing_or_overwriting_restore_destination_before_core() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        trashed = root / "notes.txt"
        trashed.touch()
        occupied = root / "occupied.txt"
        occupied.touch()

        request = MacOSFileDispositionRequest(
            MacOSFileDispositionAction.RESTORE,
            trash_path=str(trashed),
            restore_path=str(occupied),
        )
        try:
            MacOSFileDispositionSkill._parameters(request)
        except ValueError as error:
            assert "absent" in str(error)
        else:
            raise AssertionError("Restore accepted a destination that would overwrite an item.")
