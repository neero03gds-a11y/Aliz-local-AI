import pytest

from Core.skill_outcome_revision import SkillOutcomeRevisionService, SkillRevisionKind


DIGEST = "a" * 64


def test_skill_patch_is_evidence_bound_and_never_applied_automatically() -> None:
    proposal = SkillOutcomeRevisionService().propose(
        revision_id="revision:1", skill_id="skill:1", active_version="1.0.0",
        active_digest=DIGEST, kind=SkillRevisionKind.PATCH,
        outcome_evidence_ids=("outcome:e1",), change_keys=("step.timeout",),
    )
    assert proposal.diagnostic()["applied"] is False
    assert proposal.diagnostic()["automatic_overwrite"] is False
    assert proposal.diagnostic()["automatic_delete"] is False


def test_patch_requires_changes_and_rollback_forbids_patch_payload() -> None:
    service = SkillOutcomeRevisionService()
    with pytest.raises(ValueError, match="requires explicit change"):
        service.propose(revision_id="r", skill_id="s", active_version="1", active_digest=DIGEST, kind=SkillRevisionKind.PATCH, outcome_evidence_ids=("e",), change_keys=())
    with pytest.raises(ValueError, match="Only patch"):
        service.propose(revision_id="r", skill_id="s", active_version="1", active_digest=DIGEST, kind=SkillRevisionKind.ROLLBACK, outcome_evidence_ids=("e",), change_keys=("forbidden",))
