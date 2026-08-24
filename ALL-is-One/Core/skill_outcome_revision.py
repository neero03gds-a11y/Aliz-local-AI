"""Outcome-bound Skill revision proposal for SKILLS 7.16."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from hashlib import sha256
from types import MappingProxyType


class SkillRevisionKind(StrEnum):
    PATCH = "patch"
    ROLLBACK = "rollback"
    RETIRE = "retire"
    NO_CHANGE = "no_change"


@dataclass(frozen=True, slots=True)
class SkillOutcomeRevisionProposal:
    revision_id: str
    skill_id: str
    active_version: str
    active_digest: str
    kind: SkillRevisionKind
    outcome_evidence_ids: tuple[str, ...]
    change_keys: tuple[str, ...]
    proposal_digest: str

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "revision_id": self.revision_id, "skill_id": self.skill_id,
            "active_version": self.active_version, "kind": self.kind.value,
            "evidence_count": len(self.outcome_evidence_ids),
            "change_count": len(self.change_keys), "proposal_digest": self.proposal_digest,
            "applied": False, "automatic_overwrite": False, "automatic_delete": False,
        })


class SkillOutcomeRevisionService:
    def propose(
        self, *, revision_id: str, skill_id: str, active_version: str,
        active_digest: str, kind: SkillRevisionKind,
        outcome_evidence_ids: tuple[str, ...], change_keys: tuple[str, ...],
    ) -> SkillOutcomeRevisionProposal:
        if not all(value.strip() for value in (revision_id, skill_id, active_version)) or len(active_digest) != 64:
            raise ValueError("Skill revision requires exact active identity and digest.")
        if not outcome_evidence_ids or len(set(outcome_evidence_ids)) != len(outcome_evidence_ids):
            raise ValueError("Skill revision requires unique outcome evidence.")
        if kind is SkillRevisionKind.PATCH and not change_keys:
            raise ValueError("A patch revision requires explicit change keys.")
        if kind is not SkillRevisionKind.PATCH and change_keys:
            raise ValueError("Only patch revisions may contain change keys.")
        material = "\n".join((revision_id, skill_id, active_version, active_digest, kind.value, *outcome_evidence_ids, *change_keys))
        return SkillOutcomeRevisionProposal(
            revision_id, skill_id, active_version, active_digest, kind,
            outcome_evidence_ids, change_keys, sha256(material.encode("utf-8")).hexdigest(),
        )
