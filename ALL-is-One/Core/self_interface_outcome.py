"""Truthful Presentation outcome for one Core-validated UI instruction."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping

from Core.self_interface_control import (
    SelfInterfaceControlInstruction,
    SelfInterfaceControlStatus,
)


class SelfInterfaceOutcomeState(StrEnum):
    APPLIED = "applied"
    REJECTED = "rejected"
    FAILED = "failed"
    CONFIRMATION_REQUIRED = "confirmation_required"


@dataclass(frozen=True, slots=True)
class SelfInterfaceOutcomeReport:
    instruction_id: str
    intent_name: str
    target: str
    state: SelfInterfaceOutcomeState
    observed_at: datetime
    source: str = "dashboard_presentation"
    reason: str | None = None

    def __post_init__(self) -> None:
        if any(
            not value.strip()
            for value in (self.instruction_id, self.intent_name, self.target, self.source)
        ):
            raise ValueError("Self-interface outcomes require complete correlation fields.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Self-interface outcome time must be timezone-aware.")
        if self.state in {
            SelfInterfaceOutcomeState.REJECTED,
            SelfInterfaceOutcomeState.FAILED,
        } and (self.reason is None or not self.reason.strip()):
            raise ValueError("Rejected or failed self-interface outcomes require a reason.")


@dataclass(frozen=True, slots=True)
class SelfInterfaceControlOutcome:
    instruction_id: str
    intent_name: str
    target: str
    state: SelfInterfaceOutcomeState
    observed_at: datetime
    source: str
    reason: str | None

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": "self_interface_control_outcome.v1",
                "instruction_id": self.instruction_id,
                "intent_name": self.intent_name,
                "target": self.target,
                "state": self.state.value,
                "observed_at": self.observed_at.isoformat(),
                "source": self.source,
                "reason": self.reason,
                "system_operation": False,
            }
        )


class SelfInterfaceOutcomeService:
    """Accept only an exact, truthful result for one Presentation instruction."""

    def accept(
        self,
        instruction: SelfInterfaceControlInstruction,
        report: SelfInterfaceOutcomeReport,
    ) -> SelfInterfaceControlOutcome:
        if report.instruction_id != instruction.instruction_id:
            raise ValueError("Self-interface outcome instruction identity does not match.")
        if report.intent_name != instruction.intent_name:
            raise ValueError("Self-interface outcome intent does not match.")
        if report.target.casefold() != instruction.target:
            raise ValueError("Self-interface outcome target does not match.")
        if report.source != "dashboard_presentation":
            raise ValueError("Self-interface outcomes require the Presentation source.")
        if (
            instruction.status is SelfInterfaceControlStatus.CONFIRMATION_REQUIRED
            and report.state is SelfInterfaceOutcomeState.APPLIED
        ):
            raise ValueError("An unconfirmed self-interface instruction cannot be applied.")
        if (
            instruction.status is SelfInterfaceControlStatus.CONFIRMATION_REQUIRED
            and report.state
            not in {
                SelfInterfaceOutcomeState.CONFIRMATION_REQUIRED,
                SelfInterfaceOutcomeState.REJECTED,
            }
        ):
            raise ValueError("A pending UI confirmation may only remain pending or be rejected.")
        if (
            instruction.status is SelfInterfaceControlStatus.READY
            and report.state is SelfInterfaceOutcomeState.CONFIRMATION_REQUIRED
        ):
            raise ValueError("A ready self-interface instruction cannot regain confirmation state.")
        return SelfInterfaceControlOutcome(
            instruction.instruction_id,
            instruction.intent_name,
            instruction.target,
            report.state,
            report.observed_at,
            report.source,
            report.reason.strip() if report.reason else None,
        )
