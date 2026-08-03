from datetime import datetime, timezone

import pytest

from Core.self_interface_control import SelfInterfaceControlService
from Core.self_interface_outcome import (
    SelfInterfaceOutcomeReport,
    SelfInterfaceOutcomeService,
    SelfInterfaceOutcomeState,
)


def _report(instruction, state, *, reason=None, **changes):
    values = {
        "instruction_id": instruction.instruction_id,
        "intent_name": instruction.intent_name,
        "target": instruction.target,
        "state": state,
        "observed_at": datetime.now(timezone.utc),
        "reason": reason,
    }
    values.update(changes)
    return SelfInterfaceOutcomeReport(**values)


def test_applied_outcome_is_correlated_and_payload_free() -> None:
    instruction = SelfInterfaceControlService().validate(
        "window.open", "tasks", source_channel="conversation", instruction_id="intent-1"
    )
    outcome = SelfInterfaceOutcomeService().accept(
        instruction, _report(instruction, SelfInterfaceOutcomeState.APPLIED)
    )
    described = outcome.describe()
    assert described["schema"] == "self_interface_control_outcome.v1"
    assert described["instruction_id"] == "intent-1"
    assert described["state"] == "applied"
    assert described["system_operation"] is False
    assert "payload" not in described


@pytest.mark.parametrize("field,value", [("instruction_id", "other"), ("intent_name", "window.close"), ("target", "system")])
def test_outcome_rejects_mismatched_instruction_fields(field, value) -> None:
    instruction = SelfInterfaceControlService().validate(
        "window.open", "tasks", source_channel="write"
    )
    with pytest.raises(ValueError, match="match"):
        SelfInterfaceOutcomeService().accept(
            instruction,
            _report(instruction, SelfInterfaceOutcomeState.APPLIED, **{field: value}),
        )


def test_failed_and_rejected_outcomes_require_a_reason() -> None:
    instruction = SelfInterfaceControlService().validate(
        "window.open", "tasks", source_channel="dashboard"
    )
    with pytest.raises(ValueError, match="reason"):
        _report(instruction, SelfInterfaceOutcomeState.FAILED)
    rejected = SelfInterfaceOutcomeService().accept(
        instruction,
        _report(instruction, SelfInterfaceOutcomeState.REJECTED, reason="Ablak nem érhető el."),
    )
    assert rejected.reason == "Ablak nem érhető el."


def test_unconfirmed_layout_reset_cannot_claim_application() -> None:
    service = SelfInterfaceControlService()
    pending = service.validate("layout.reset", "workspace", source_channel="write")
    with pytest.raises(ValueError, match="unconfirmed"):
        SelfInterfaceOutcomeService().accept(
            pending, _report(pending, SelfInterfaceOutcomeState.APPLIED)
        )
    waiting = SelfInterfaceOutcomeService().accept(
        pending, _report(pending, SelfInterfaceOutcomeState.CONFIRMATION_REQUIRED)
    )
    assert waiting.state is SelfInterfaceOutcomeState.CONFIRMATION_REQUIRED

    rejected = SelfInterfaceOutcomeService().accept(
        pending,
        _report(
            pending,
            SelfInterfaceOutcomeState.REJECTED,
            reason="A felhasználó megszakította a megerősítést.",
        ),
    )
    assert rejected.state is SelfInterfaceOutcomeState.REJECTED

    confirmed = service.confirm(pending)
    applied = SelfInterfaceOutcomeService().accept(
        confirmed, _report(confirmed, SelfInterfaceOutcomeState.APPLIED)
    )
    assert applied.state is SelfInterfaceOutcomeState.APPLIED


def test_outcome_rejects_non_presentation_source_and_naive_time() -> None:
    instruction = SelfInterfaceControlService().validate(
        "window.close", "settings", source_channel="widget"
    )
    with pytest.raises(ValueError, match="timezone"):
        _report(
            instruction,
            SelfInterfaceOutcomeState.APPLIED,
            observed_at=datetime.now(),
        )
    with pytest.raises(ValueError, match="Presentation source"):
        SelfInterfaceOutcomeService().accept(
            instruction,
            _report(
                instruction,
                SelfInterfaceOutcomeState.APPLIED,
                source="provider",
            ),
        )
