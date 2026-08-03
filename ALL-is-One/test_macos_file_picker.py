from pathlib import Path
from tempfile import TemporaryDirectory

from Core.action_authorization import ActionAuthorizationStatus, ExplicitActionApproval
from Core.action_execution import ActionExecutionStatus
from Core.decision import DecisionStatus, PolicyLevel
from Integrations.macOS.file_picker_integration import FilePickerResult, MacOSFilePickerIntegration
from Skills.macos_file_picker import (
    FilePickerSelectionKind,
    MacOSFilePickerRequest,
    MacOSFilePickerSkill,
)
from test_session_scoped_authorization import _core as _active_owner_core


def test_picker_is_low_one_use_and_selected_path_stays_out_of_audit() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        chosen = root / "private-note.txt"
        chosen.write_text("private", encoding="utf-8")
        core, authentication = _active_owner_core(directory)
        skill = MacOSFilePickerSkill()
        decision = skill.propose(
            core,
            MacOSFilePickerRequest(FilePickerSelectionKind.FILE, authentication),
        )
        assert decision.status is DecisionStatus.PROPOSED
        assert decision.policy_requirements is not None
        assert decision.policy_requirements.level is PolicyLevel.LOW
        issued = core.approve_action(
            decision.id, ExplicitActionApproval(decision.id, authentication.identity_id, "test")
        )
        assert issued.approved_action is not None
        consumed, execution, result = skill.execute(
            core,
            issued.approved_action.id,
            MacOSFilePickerIntegration(
                platform_name="Darwin",
                attempt=lambda kind, multiple, maximum: FilePickerResult((str(chosen),)),
            ),
        )
        assert consumed.status is ActionAuthorizationStatus.CONSUMABLE
        assert execution is not None and execution.status is ActionExecutionStatus.SUCCESS
        assert result is not None and result.selected_paths == (str(chosen.resolve()),)
        assert str(chosen) not in repr(core.action_executions)
        retry, retry_execution, retry_result = skill.execute(
            core, issued.approved_action.id, MacOSFilePickerIntegration(platform_name="Darwin")
        )
        assert retry.status is ActionAuthorizationStatus.ALREADY_CONSUMED
        assert retry_execution is None and retry_result is None
        core.stop()


def test_picker_cancel_is_successful_without_selection_and_mismatch_fails() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        folder = root / "folder"
        folder.mkdir()
        core, authentication = _active_owner_core(directory)
        skill = MacOSFilePickerSkill()

        cancelled_decision = skill.propose(
            core, MacOSFilePickerRequest(FilePickerSelectionKind.FOLDER, authentication)
        )
        cancelled_action = core.approve_action(
            cancelled_decision.id,
            ExplicitActionApproval(cancelled_decision.id, authentication.identity_id, "test"),
        ).approved_action
        assert cancelled_action is not None
        _, cancelled_execution, cancelled = skill.execute(
            core,
            cancelled_action.id,
            MacOSFilePickerIntegration(
                platform_name="Darwin",
                attempt=lambda kind, multiple, maximum: FilePickerResult(cancelled=True),
            ),
        )
        assert cancelled_execution is not None and cancelled_execution.status is ActionExecutionStatus.SUCCESS
        assert cancelled is not None and cancelled.cancelled is True

        mismatch_decision = skill.propose(
            core, MacOSFilePickerRequest(FilePickerSelectionKind.FILE, authentication)
        )
        mismatch_action = core.approve_action(
            mismatch_decision.id,
            ExplicitActionApproval(mismatch_decision.id, authentication.identity_id, "test"),
        ).approved_action
        assert mismatch_action is not None
        _, mismatch_execution, mismatch = skill.execute(
            core,
            mismatch_action.id,
            MacOSFilePickerIntegration(
                platform_name="Darwin",
                attempt=lambda kind, multiple, maximum: FilePickerResult((str(folder),)),
            ),
        )
        assert mismatch_execution is not None and mismatch_execution.status is ActionExecutionStatus.FAILED
        assert mismatch is not None and mismatch.reason == "picker_result_mismatch"
        core.stop()
