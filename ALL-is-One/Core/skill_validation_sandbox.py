"""Deterministic, non-executing Skill validation contract for SKILLS 7.14."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.skill_proposal_package import SkillProposalPackage


class ValidationCaseKind(StrEnum):
    DETERMINISTIC_OUTPUT = "deterministic_output"
    DENIED_ACCESS = "denied_access"
    PERMISSION_BOUNDARY = "permission_boundary"
    FAILURE_ROLLBACK = "failure_rollback"
    PAYLOAD_BOUND = "payload_bound"


@dataclass(frozen=True, slots=True)
class SkillValidationCaseResult:
    case_id: str
    kind: ValidationCaseKind
    passed: bool
    evidence_id: str

    def __post_init__(self) -> None:
        if not self.case_id.strip() or not self.evidence_id.strip():
            raise ValueError("Skill validation results require identity and evidence.")


@dataclass(frozen=True, slots=True)
class SkillValidationReport:
    report_id: str
    proposal_id: str
    proposal_digest: str
    case_results: tuple[SkillValidationCaseResult, ...]
    passed: bool

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "report_id": self.report_id, "proposal_id": self.proposal_id,
            "case_count": len(self.case_results), "passed": self.passed,
            "executed_skill": False, "activated_skill": False,
        })


class SkillValidationSandboxService:
    REQUIRED_KINDS = frozenset(ValidationCaseKind)

    def assess(
        self, *, report_id: str, proposal: SkillProposalPackage,
        results: Iterable[SkillValidationCaseResult],
    ) -> SkillValidationReport:
        values = tuple(results)
        if not report_id.strip() or not values or len(values) > 64:
            raise ValueError("Skill validation report requires bounded results.")
        if len({item.case_id for item in values}) != len(values):
            raise ValueError("Skill validation case identifiers must be unique.")
        kinds = {item.kind for item in values}
        passed = self.REQUIRED_KINDS.issubset(kinds) and all(item.passed for item in values)
        return SkillValidationReport(report_id, proposal.proposal_id, proposal.content_digest, values, passed)
