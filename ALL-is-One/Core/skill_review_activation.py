"""Evidence-bound activation authorization for SKILLS 7.15."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType

from Core.skill_proposal_package import SkillProposalPackage
from Core.skill_validation_sandbox import SkillValidationReport


class SkillReviewDecision(StrEnum):
    APPROVE = "approve"
    REJECT = "reject"


@dataclass(frozen=True, slots=True)
class SkillActivationAuthorization:
    authorization_id: str
    proposal_id: str
    proposal_digest: str
    validation_report_id: str
    owner_evidence_id: str
    policy_evidence_id: str
    signing_key_id: str
    decision: SkillReviewDecision

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "authorization_id": self.authorization_id, "proposal_id": self.proposal_id,
            "decision": self.decision.value, "signed": bool(self.signing_key_id),
            "registry_update_required": self.decision is SkillReviewDecision.APPROVE,
            "registry_updated": False, "runtime_activated": False,
        })


class SkillReviewActivationService:
    def review(
        self, *, authorization_id: str, proposal: SkillProposalPackage,
        validation: SkillValidationReport, decision: SkillReviewDecision,
        owner_evidence_id: str, policy_evidence_id: str, signing_key_id: str,
    ) -> SkillActivationAuthorization:
        if validation.proposal_id != proposal.proposal_id or validation.proposal_digest != proposal.content_digest:
            raise ValueError("Validation report must match the exact Skill proposal.")
        if decision is SkillReviewDecision.APPROVE and not validation.passed:
            raise ValueError("A failed Skill validation cannot be approved.")
        if not all(value.strip() for value in (authorization_id, owner_evidence_id, policy_evidence_id, signing_key_id)):
            raise ValueError("Skill review requires owner, Policy and signing evidence.")
        return SkillActivationAuthorization(
            authorization_id, proposal.proposal_id, proposal.content_digest,
            validation.report_id, owner_evidence_id, policy_evidence_id,
            signing_key_id, decision,
        )
