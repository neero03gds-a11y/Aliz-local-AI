from Core.procedural_learning_candidate import ProceduralLearningCandidate
from Core.skill_proposal_package import SkillProposalPackageService
from Core.skill_validation_sandbox import (
    SkillValidationCaseResult, SkillValidationSandboxService, ValidationCaseKind,
)


def proposal():
    candidate = ProceduralLearningCandidate("c", "application.open", "macos", ("o",), ("e",), ("step",))
    return SkillProposalPackageService().build(
        proposal_id="p", skill_id="s", version="1", candidate=candidate,
        platform_ids=("macos",), dependency_ids=(), permission_ids=(), risk_ids=("low",),
    )


def result(kind: ValidationCaseKind, passed: bool = True) -> SkillValidationCaseResult:
    return SkillValidationCaseResult(f"case:{kind.value}", kind, passed, f"e:{kind.value}")


def test_validation_requires_every_safety_case_and_never_executes_skill() -> None:
    service = SkillValidationSandboxService()
    report = service.assess(report_id="r", proposal=proposal(), results=tuple(result(kind) for kind in ValidationCaseKind))
    assert report.passed is True
    assert report.diagnostic()["executed_skill"] is False
    incomplete = service.assess(report_id="r2", proposal=proposal(), results=(result(ValidationCaseKind.DETERMINISTIC_OUTPUT),))
    assert incomplete.passed is False
