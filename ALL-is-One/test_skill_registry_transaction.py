import pytest

from Core.procedural_learning_candidate import ProceduralLearningCandidate
from Core.skill_proposal_package import SkillProposalPackageService
from Core.skill_registry_transaction import SkillRegistryState, SkillRegistryTransactionService
from Core.skill_review_activation import SkillActivationAuthorization, SkillReviewDecision


def objects(auth_id: str = "auth:1"):
    candidate = ProceduralLearningCandidate("c", "application.open", "macos", ("o",), ("e",), ("step",))
    proposal = SkillProposalPackageService().build(proposal_id="p", skill_id="skill:open", version="1.0.0", candidate=candidate, platform_ids=("macos",), dependency_ids=(), permission_ids=(), risk_ids=("low",))
    authorization = SkillActivationAuthorization(auth_id, proposal.proposal_id, proposal.content_digest, "report:1", "owner:e", "policy:e", "key:owner", SkillReviewDecision.APPROVE)
    return proposal, authorization


def test_registry_transaction_is_revision_bound_and_replay_protected() -> None:
    proposal, authorization = objects()
    service = SkillRegistryTransactionService()
    result = service.apply(SkillRegistryState(0, {}), expected_revision=0, proposal=proposal, authorization=authorization)
    assert result.after_state.entries[proposal.skill_id].content_digest == proposal.content_digest
    with pytest.raises(ValueError, match="replay"):
        service.apply(result.after_state, expected_revision=1, proposal=proposal, authorization=authorization)


def test_registry_transaction_rejects_stale_revision() -> None:
    proposal, authorization = objects()
    with pytest.raises(ValueError, match="revision conflict"):
        SkillRegistryTransactionService().apply(SkillRegistryState(1, {}), expected_revision=0, proposal=proposal, authorization=authorization)
