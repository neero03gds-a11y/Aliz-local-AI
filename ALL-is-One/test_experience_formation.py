from datetime import datetime, timezone

from Core.experience_formation import ExperienceCandidateState, ExperienceFormationService
from Core.outcome_evaluation import OutcomeEvaluation, OutcomeEvaluationState


def test_experience_formation_creates_only_noncanonical_candidate() -> None:
    outcome = OutcomeEvaluation(
        "eval:1", "action:1", ("expected:1",), ("evidence:1",),
        OutcomeEvaluationState.PARTIAL, 0.7, "owner:feedback:1",
    )
    candidate = ExperienceFormationService().form(
        candidate_id="experience:1", event_reference="event:1", outcome=outcome,
        consequence_reference_ids=("consequence:1",), formed_at=datetime.now(timezone.utc),
    )
    assert candidate.state is ExperienceCandidateState.OWNER_CONFIRMED
    assert candidate.diagnostic()["is_canonical"] is False
    assert candidate.diagnostic()["automatic_learning"] is False


def test_experience_without_evidence_stays_insufficient() -> None:
    outcome = OutcomeEvaluation("eval:2", "action:2", (), (), OutcomeEvaluationState.UNKNOWN, 0.0)
    candidate = ExperienceFormationService().form(
        candidate_id="experience:2", event_reference="event:2", outcome=outcome,
        consequence_reference_ids=(), formed_at=datetime.now(timezone.utc),
    )
    assert candidate.state is ExperienceCandidateState.INSUFFICIENT_EVIDENCE
