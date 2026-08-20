from Core.procedural_learning_candidate import ProceduralLearningCandidate
from Core.skill_proposal_package import SkillProposalPackageService


def candidate() -> ProceduralLearningCandidate:
    return ProceduralLearningCandidate("candidate:1", "application.open", "macos", ("outcome:1",), ("e1",), ("step.discover", "step.open"))


def test_skill_proposal_is_versioned_digest_bound_and_inactive() -> None:
    proposal = SkillProposalPackageService().build(
        proposal_id="proposal:1", skill_id="application.open.safe", version="0.1.0",
        candidate=candidate(), platform_ids=("macos",), dependency_ids=("applications.discovery",),
        permission_ids=("applications.open",), risk_ids=("low",),
    )
    assert len(proposal.content_digest) == 64
    assert proposal.diagnostic()["active"] is False
    assert proposal.diagnostic()["execution_enabled"] is False
