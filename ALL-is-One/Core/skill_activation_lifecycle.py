"""Storage and runtime-safe Skill activation/rollback orchestration."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from Core.skill_proposal_package import SkillProposalPackage
from Core.skill_registry_rollback import SkillRegistryRollbackProof, SkillRegistryRollbackService
from Core.skill_registry_storage import SkillRegistryStorage
from Core.skill_registry_transaction import SkillRegistryEntry, SkillRegistryState, SkillRegistryTransactionService
from Core.skill_review_activation import SkillActivationAuthorization
from Core.skill_runtime import SkillRuntime
from Core.skill_runtime_loader import SkillRuntimeLoader, TrustedSkillFactory


@dataclass(frozen=True, slots=True)
class SkillActivationLifecycleResult:
    state: SkillRegistryState
    runtime: SkillRuntime
    previous_entry: SkillRegistryEntry | None


class SkillActivationLifecycleService:
    def __init__(self) -> None:
        self._transactions = SkillRegistryTransactionService()
        self._rollbacks = SkillRegistryRollbackService()
        self._storage = SkillRegistryStorage()
        self._loader = SkillRuntimeLoader()

    def activate(
        self, path: str | Path, *, proposal: SkillProposalPackage,
        authorization: SkillActivationAuthorization,
        factories: Mapping[str, TrustedSkillFactory],
    ) -> SkillActivationLifecycleResult:
        before = self._storage.load(path)
        transaction = self._transactions.apply(
            before, expected_revision=before.revision, proposal=proposal,
            authorization=authorization,
        )
        runtime = self._loader.load(transaction.after_state, factories=factories)
        self._storage.commit(path, transaction.after_state, expected_revision=before.revision)
        return SkillActivationLifecycleResult(transaction.after_state, runtime, transaction.previous_entry)

    def rollback(
        self, path: str | Path, *, proof: SkillRegistryRollbackProof,
        previous_entry: SkillRegistryEntry | None,
        factories: Mapping[str, TrustedSkillFactory],
    ) -> SkillActivationLifecycleResult:
        before = self._storage.load(path)
        restored = self._rollbacks.apply(
            before, expected_revision=before.revision, proof=proof,
            previous_entry=previous_entry,
        )
        runtime = self._loader.load(restored, factories=factories)
        self._storage.commit(path, restored, expected_revision=before.revision)
        return SkillActivationLifecycleResult(restored, runtime, previous_entry)
