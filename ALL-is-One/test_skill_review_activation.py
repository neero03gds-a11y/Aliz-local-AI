import pytest

from Core.procedural_learning_candidate import ProceduralLearningCandidate
from Core.skill_proposal_package import SkillProposalPackageService
from Core.skill_review_activation import SkillReviewActivationService, SkillReviewDecision
from Core.skill_validation_sandbox import SkillValidationCaseResult, SkillValidationSandboxService, ValidationCaseKind


def objects(passed: bool = True):
    candidate = ProceduralLearningCandidate("c", "application.open", "macos", ("o",), ("e",), ("step",))
    proposal = SkillProposalPackageService().build(proposal_id="p", skill_id="s", version="1", candidate=candidate, platform_ids=("macos",), dependency_ids=(), permission_ids=(), risk_ids=("low",))
    results = tuple(SkillValidationCaseResult(f"c:{kind.value}", kind, passed, f"e:{kind.value}") for kind in ValidationCaseKind)
    validation = SkillValidationSandboxService().assess(report_id="r", proposal=proposal, results=results)
    return proposal, validation


def test_approved_skill_still_requires_separate_registry_update() -> None:
    proposal, validation = objects()
    authorization = SkillReviewActivationService().review(
        authorization_id="a", proposal=proposal, validation=validation,
        decision=SkillReviewDecision.APPROVE, owner_evidence_id="owner:e",
        policy_evidence_id="policy:e", signing_key_id="key:owner",
    )
    assert authorization.diagnostic()["registry_update_required"] is True
    assert authorization.diagnostic()["registry_updated"] is False
    assert authorization.diagnostic()["runtime_activated"] is False


def test_failed_validation_cannot_be_approved() -> None:
    proposal, validation = objects(False)
    with pytest.raises(ValueError, match="cannot be approved"):
        SkillReviewActivationService().review(
            authorization_id="a", proposal=proposal, validation=validation,
            decision=SkillReviewDecision.APPROVE, owner_evidence_id="owner:e",
            policy_evidence_id="policy:e", signing_key_id="key:owner",
        )
