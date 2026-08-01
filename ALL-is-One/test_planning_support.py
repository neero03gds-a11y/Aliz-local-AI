from datetime import datetime, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatementKind,
)
from Core.planning_support import (
    PlanGateKind,
    PlanGateRequirement,
    PlanningGoal,
    PlanningProposalStatus,
    PlanningSupportService,
    PlanStepProposal,
)


NOW = datetime(2026, 8, 1, 16, 0, tzinfo=timezone.utc)


def statement(identifier: str = "fact-1", confidence: float = 0.9):
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        identifier,
        "test",
        confidence,
        NOW,
    )
    return CognitionEvidenceService()._sourced(
        CognitionStatementKind.CONTEXT_ASSERTION,
        {"capability": "calendar.open"},
        evidence,
    )


def goal() -> PlanningGoal:
    return PlanningGoal("goal.open_calendar", "Open the verified calendar application.", "user")


def steps() -> tuple[PlanStepProposal, ...]:
    return (
        PlanStepProposal(
            "step.discover",
            "Resolve a verified application candidate.",
            (PlanGateRequirement(PlanGateKind.CAPABILITY, "platform.application.discovery"),),
        ),
        PlanStepProposal(
            "step.review",
            "Present the intended operation for review.",
            (
                PlanGateRequirement(PlanGateKind.POLICY, "policy.operation.open"),
                PlanGateRequirement(PlanGateKind.APPROVAL, "approval.explicit.once"),
            ),
            ("step.discover",),
        ),
    )


def test_prepares_non_executable_evidence_bound_plan() -> None:
    proposal = PlanningSupportService().prepare(
        goal=goal(),
        steps=steps(),
        supporting_statements=(statement(),),
        confidence_cap=0.8,
    )

    assert proposal.status is PlanningProposalStatus.PROPOSED
    assert proposal.confidence == 0.8
    assert not proposal.is_executable
    assert not proposal.is_task
    assert not proposal.is_approved
    assert len(proposal.evidence_ids) == 1


def test_plan_requires_at_least_one_explicit_gate_per_step() -> None:
    with pytest.raises(ValueError, match="at least one explicit gate"):
        PlanStepProposal("step.invalid", "Invalid step", ())


def test_plan_dependencies_must_point_backward() -> None:
    invalid = (
        PlanStepProposal(
            "step.first",
            "First",
            (PlanGateRequirement(PlanGateKind.CONTEXT, "context.goal"),),
            ("step.later",),
        ),
        PlanStepProposal(
            "step.later",
            "Later",
            (PlanGateRequirement(PlanGateKind.CAPABILITY, "capability.test"),),
        ),
    )

    with pytest.raises(ValueError, match="earlier step"):
        PlanningSupportService().prepare(
            goal=goal(),
            steps=invalid,
            supporting_statements=(statement(),),
        )


def test_plan_rejects_duplicate_step_ids() -> None:
    duplicate = (
        PlanStepProposal(
            "step.same",
            "First",
            (PlanGateRequirement(PlanGateKind.CONTEXT, "context.goal"),),
        ),
        PlanStepProposal(
            "step.same",
            "Second",
            (PlanGateRequirement(PlanGateKind.CAPABILITY, "capability.test"),),
        ),
    )

    with pytest.raises(ValueError, match="step ids must be unique"):
        PlanningSupportService().prepare(
            goal=goal(),
            steps=duplicate,
            supporting_statements=(statement(),),
        )


def test_plan_requires_cognition_evidence() -> None:
    with pytest.raises(ValueError, match="at least one cognition statement"):
        PlanningSupportService().prepare(goal=goal(), steps=steps(), supporting_statements=())


def test_symbolic_gate_identifier_rejects_paths_and_spaces() -> None:
    with pytest.raises(ValueError, match="symbolic dotted identifiers"):
        PlanGateRequirement(PlanGateKind.CAPABILITY, "/Applications/Calendar.app")
    with pytest.raises(ValueError, match="symbolic dotted identifiers"):
        PlanGateRequirement(PlanGateKind.CAPABILITY, "open calendar")


def test_diagnostic_does_not_expose_goal_or_step_text() -> None:
    proposal = PlanningSupportService().prepare(
        goal=PlanningGoal("goal.private", "Private goal text", "user"),
        steps=(
            PlanStepProposal(
                "step.private",
                "Private step text",
                (PlanGateRequirement(PlanGateKind.USER_CHOICE, "choice.target"),),
            ),
        ),
        supporting_statements=(statement(),),
    )
    diagnostic = dict(proposal.diagnostic())

    assert diagnostic["gate_kinds"] == ("user_choice",)
    assert "Private goal text" not in repr(diagnostic)
    assert "Private step text" not in repr(diagnostic)


def test_plan_confidence_cannot_exceed_weakest_statement() -> None:
    proposal = PlanningSupportService().prepare(
        goal=goal(),
        steps=steps(),
        supporting_statements=(statement("one", 0.7), statement("two", 0.9)),
    )

    assert proposal.confidence == 0.7
