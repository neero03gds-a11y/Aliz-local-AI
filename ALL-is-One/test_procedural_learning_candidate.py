import pytest

from Core.procedural_learning_candidate import (
    ProceduralLearningCandidateService, ProcedureOutcomeEvidence, ProcedureOutcomeKind,
)


def evidence(identifier: str, kind: ProcedureOutcomeKind, platform: str = "macos") -> ProcedureOutcomeEvidence:
    return ProcedureOutcomeEvidence(identifier, kind, "application.open", platform, (f"e:{identifier}",))


def test_procedural_candidate_requires_correction_and_stays_inactive() -> None:
    candidate = ProceduralLearningCandidateService().propose(
        candidate_id="procedure:1",
        outcomes=(evidence("success", ProcedureOutcomeKind.SUCCESS), evidence("correction", ProcedureOutcomeKind.CORRECTION)),
        proposed_step_keys=("step.discover", "step.open"),
    )
    assert candidate.diagnostic()["is_skill"] is False
    assert candidate.diagnostic()["active"] is False
    assert candidate.diagnostic()["execution_enabled"] is False


def test_procedural_candidate_rejects_unreviewed_pattern_or_mixed_scope() -> None:
    with pytest.raises(ValueError, match="correction evidence"):
        ProceduralLearningCandidateService().propose(
            candidate_id="p", outcomes=(evidence("success", ProcedureOutcomeKind.SUCCESS),), proposed_step_keys=("step",),
        )
    with pytest.raises(ValueError, match="share operation kind and platform"):
        ProceduralLearningCandidateService().propose(
            candidate_id="p", outcomes=(evidence("a", ProcedureOutcomeKind.CORRECTION), evidence("b", ProcedureOutcomeKind.SUCCESS, "linux")), proposed_step_keys=("step",),
        )
