"""Non-executable planning proposals for Cognition 20.4.

Plans describe possible ordered steps and their required gates.  They expose
no structured command/path parameter, credential, approval, executable
callback or Task lifecycle state.  Step summaries are inert display text. A
separate Core process would be required to turn any reviewed plan step into a
Task, OperationRequest or ActionProposal.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from re import fullmatch
from types import MappingProxyType
from uuid import uuid4

from Core.cognition_evidence import CognitionStatement


class PlanGateKind(StrEnum):
    CAPABILITY = "capability"
    POLICY = "policy"
    APPROVAL = "approval"
    USER_CHOICE = "user_choice"
    CONTEXT = "context"


class PlanGateStatus(StrEnum):
    REQUIRED = "required"
    UNKNOWN = "unknown"


class PlanningProposalStatus(StrEnum):
    PROPOSED = "proposed"


@dataclass(frozen=True, slots=True)
class PlanningGoal:
    goal_id: str
    summary: str
    source: str

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.goal_id, self.summary, self.source)):
            raise ValueError("Planning goals require id, summary and source.")
        if len(self.summary) > 500:
            raise ValueError("Planning goal summaries are limited to 500 characters.")


@dataclass(frozen=True, slots=True)
class PlanGateRequirement:
    kind: PlanGateKind
    identifier: str
    status: PlanGateStatus = PlanGateStatus.REQUIRED

    def __post_init__(self) -> None:
        if not _is_symbolic_identifier(self.identifier):
            raise ValueError("Plan gate identifiers must be symbolic dotted identifiers.")


@dataclass(frozen=True, slots=True)
class PlanStepProposal:
    step_id: str
    summary: str
    gates: tuple[PlanGateRequirement, ...]
    depends_on: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not _is_symbolic_identifier(self.step_id):
            raise ValueError("Plan step ids must be symbolic dotted identifiers.")
        if not self.summary.strip() or len(self.summary) > 500:
            raise ValueError("Plan step summaries must contain at most 500 characters.")
        if not self.gates:
            raise ValueError("Every proposed plan step requires at least one explicit gate.")
        if len(set(self.gates)) != len(self.gates):
            raise ValueError("Plan step gate requirements must be unique.")
        if len(set(self.depends_on)) != len(self.depends_on):
            raise ValueError("Plan step dependencies must be unique.")
        if any(not _is_symbolic_identifier(item) for item in self.depends_on):
            raise ValueError("Plan step dependencies must use symbolic step ids.")
        if self.step_id in self.depends_on:
            raise ValueError("A plan step cannot depend on itself.")


@dataclass(frozen=True, slots=True)
class PlanningProposal:
    goal: PlanningGoal
    steps: tuple[PlanStepProposal, ...]
    supporting_statement_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    confidence: float
    status: PlanningProposalStatus = PlanningProposalStatus.PROPOSED
    proposal_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.steps:
            raise ValueError("A planning proposal requires at least one step.")
        step_ids = tuple(step.step_id for step in self.steps)
        if len(set(step_ids)) != len(step_ids):
            raise ValueError("Planning proposal step ids must be unique.")
        known: set[str] = set()
        for step in self.steps:
            if any(dependency not in known for dependency in step.depends_on):
                raise ValueError("Plan dependencies must refer to an earlier step.")
            known.add(step.step_id)
        if not self.supporting_statement_ids or not self.evidence_ids:
            raise ValueError("Planning proposals require statements and evidence.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Planning confidence must be between 0.0 and 1.0.")
        _validate_time(self.created_at, "Planning proposal creation time")

    @property
    def is_executable(self) -> bool:
        return False

    @property
    def is_task(self) -> bool:
        return False

    @property
    def is_approved(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "proposal_id": self.proposal_id,
                "goal_id": self.goal.goal_id,
                "status": self.status.value,
                "step_count": len(self.steps),
                "gate_kinds": tuple(
                    sorted({gate.kind.value for step in self.steps for gate in step.gates})
                ),
                "supporting_statement_count": len(self.supporting_statement_ids),
                "evidence_count": len(self.evidence_ids),
                "confidence": self.confidence,
                "is_executable": False,
                "is_task": False,
                "is_approved": False,
                "created_at": self.created_at.isoformat(),
            }
        )


class PlanningSupportService:
    """Validate an explicit plan shape and bind it to cognition evidence."""

    def prepare(
        self,
        *,
        goal: PlanningGoal,
        steps: tuple[PlanStepProposal, ...],
        supporting_statements: tuple[CognitionStatement, ...],
        confidence_cap: float = 1.0,
    ) -> PlanningProposal:
        if not supporting_statements:
            raise ValueError("Planning support requires at least one cognition statement.")
        if any(not isinstance(item, CognitionStatement) for item in supporting_statements):
            raise TypeError("Planning support accepts CognitionStatement evidence only.")
        if not 0.0 <= confidence_cap <= 1.0:
            raise ValueError("Planning confidence cap must be between 0.0 and 1.0.")
        statement_ids = tuple(dict.fromkeys(item.statement_id for item in supporting_statements))
        evidence_ids = tuple(
            dict.fromkeys(
                reference.evidence_id
                for statement in supporting_statements
                for reference in statement.evidence
            )
        )
        confidence = min(confidence_cap, *(item.confidence for item in supporting_statements))
        return PlanningProposal(goal, steps, statement_ids, evidence_ids, confidence)


def _is_symbolic_identifier(value: str) -> bool:
    return bool(fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", value.strip()))


def _validate_time(value: datetime, label: str) -> None:
    if value.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
