"""Inactive versioned Skill proposal package for SKILLS 7.13."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from hashlib import sha256
from types import MappingProxyType

from Core.procedural_learning_candidate import ProceduralLearningCandidate


@dataclass(frozen=True, slots=True)
class SkillProposalPackage:
    proposal_id: str
    skill_id: str
    version: str
    source_candidate_id: str
    platform_ids: tuple[str, ...]
    dependency_ids: tuple[str, ...]
    permission_ids: tuple[str, ...]
    risk_ids: tuple[str, ...]
    step_keys: tuple[str, ...]
    content_digest: str

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.proposal_id, self.skill_id, self.version, self.source_candidate_id)):
            raise ValueError("Skill proposal package requires stable identity and version.")
        for values in (self.platform_ids, self.dependency_ids, self.permission_ids, self.risk_ids, self.step_keys):
            if len(set(values)) != len(values):
                raise ValueError("Skill proposal package references must be unique.")
        if not self.platform_ids or not self.step_keys or len(self.content_digest) != 64:
            raise ValueError("Skill proposal requires platform, steps and SHA-256 digest.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "proposal_id": self.proposal_id, "skill_id": self.skill_id, "version": self.version,
            "platform_count": len(self.platform_ids), "dependency_count": len(self.dependency_ids),
            "permission_count": len(self.permission_ids), "risk_count": len(self.risk_ids),
            "content_digest": self.content_digest, "active": False,
            "registered": False, "execution_enabled": False,
        })


class SkillProposalPackageService:
    def build(
        self, *, proposal_id: str, skill_id: str, version: str,
        candidate: ProceduralLearningCandidate, platform_ids: tuple[str, ...],
        dependency_ids: tuple[str, ...], permission_ids: tuple[str, ...],
        risk_ids: tuple[str, ...],
    ) -> SkillProposalPackage:
        if candidate.platform not in platform_ids:
            raise ValueError("Proposal platforms must contain the candidate platform.")
        material = "\n".join((skill_id, version, candidate.candidate_id, *platform_ids,
                               *dependency_ids, *permission_ids, *risk_ids, *candidate.proposed_step_keys))
        return SkillProposalPackage(
            proposal_id, skill_id, version, candidate.candidate_id, platform_ids,
            dependency_ids, permission_ids, risk_ids, candidate.proposed_step_keys,
            sha256(material.encode("utf-8")).hexdigest(),
        )
