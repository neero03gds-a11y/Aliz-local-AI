"""Exact before-state rollback proof for Skill Registry transactions."""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256

from Core.skill_registry_transaction import (
    SkillRegistryEntry, SkillRegistryState, SkillRegistryTransactionResult,
)


@dataclass(frozen=True, slots=True)
class SkillRegistryRollbackProof:
    rollback_id: str
    target_skill_id: str
    expected_current_digest: str
    restored_digest: str | None
    evidence_id: str
    proof_digest: str


class SkillRegistryRollbackService:
    def prepare(
        self, *, rollback_id: str, transaction: SkillRegistryTransactionResult,
        evidence_id: str,
    ) -> SkillRegistryRollbackProof:
        current = transaction.after_state.entries[transaction.skill_id]
        restored = transaction.previous_entry.content_digest if transaction.previous_entry else None
        material = "\n".join((rollback_id, transaction.skill_id, current.content_digest, restored or "absent", evidence_id))
        return SkillRegistryRollbackProof(
            rollback_id, transaction.skill_id, current.content_digest, restored,
            evidence_id, sha256(material.encode("utf-8")).hexdigest(),
        )

    def apply(
        self, state: SkillRegistryState, *, expected_revision: int,
        proof: SkillRegistryRollbackProof, previous_entry: SkillRegistryEntry | None,
    ) -> SkillRegistryState:
        if state.revision != expected_revision:
            raise ValueError("Skill Registry rollback revision conflict.")
        current = state.entries.get(proof.target_skill_id)
        if current is None or current.content_digest != proof.expected_current_digest:
            raise ValueError("Skill Registry rollback target no longer matches the reviewed state.")
        expected_restored = previous_entry.content_digest if previous_entry else None
        if expected_restored != proof.restored_digest:
            raise ValueError("Skill Registry rollback previous state does not match the proof.")
        entries = dict(state.entries)
        if previous_entry is None:
            entries.pop(proof.target_skill_id)
        else:
            entries[proof.target_skill_id] = previous_entry
        return SkillRegistryState(state.revision + 1, entries, state.consumed_authorization_ids)
