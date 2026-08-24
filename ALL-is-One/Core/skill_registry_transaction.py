"""Immutable replay-protected Skill Registry transaction proof."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from Core.skill_proposal_package import SkillProposalPackage
from Core.skill_review_activation import SkillActivationAuthorization, SkillReviewDecision


@dataclass(frozen=True, slots=True)
class SkillRegistryEntry:
    skill_id: str
    version: str
    content_digest: str
    activation_authorization_id: str


@dataclass(frozen=True, slots=True)
class SkillRegistryState:
    revision: int
    entries: Mapping[str, SkillRegistryEntry]
    consumed_authorization_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.revision < 0 or len(set(self.consumed_authorization_ids)) != len(self.consumed_authorization_ids):
            raise ValueError("Skill Registry state is invalid.")
        object.__setattr__(self, "entries", MappingProxyType(dict(self.entries)))


@dataclass(frozen=True, slots=True)
class SkillRegistryTransactionResult:
    before_revision: int
    after_state: SkillRegistryState
    skill_id: str
    previous_entry: SkillRegistryEntry | None


class SkillRegistryTransactionService:
    def apply(
        self, state: SkillRegistryState, *, expected_revision: int,
        proposal: SkillProposalPackage, authorization: SkillActivationAuthorization,
    ) -> SkillRegistryTransactionResult:
        if state.revision != expected_revision:
            raise ValueError("Skill Registry revision conflict.")
        if authorization.decision is not SkillReviewDecision.APPROVE:
            raise ValueError("Only approved Skill authorization may enter the Registry.")
        if authorization.proposal_id != proposal.proposal_id or authorization.proposal_digest != proposal.content_digest:
            raise ValueError("Skill Registry authorization must match the exact proposal.")
        if authorization.authorization_id in state.consumed_authorization_ids:
            raise ValueError("Skill Registry authorization replay is forbidden.")
        previous = state.entries.get(proposal.skill_id)
        entries = dict(state.entries)
        entries[proposal.skill_id] = SkillRegistryEntry(
            proposal.skill_id, proposal.version, proposal.content_digest, authorization.authorization_id,
        )
        after = SkillRegistryState(
            state.revision + 1, entries,
            state.consumed_authorization_ids + (authorization.authorization_id,),
        )
        return SkillRegistryTransactionResult(state.revision, after, proposal.skill_id, previous)
