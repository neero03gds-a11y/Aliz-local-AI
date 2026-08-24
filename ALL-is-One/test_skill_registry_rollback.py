import pytest

from Core.skill_registry_rollback import SkillRegistryRollbackService
from Core.skill_registry_transaction import SkillRegistryState, SkillRegistryTransactionService
from test_skill_registry_transaction import objects


def test_rollback_restores_exact_absent_before_state() -> None:
    proposal, authorization = objects()
    transaction = SkillRegistryTransactionService().apply(SkillRegistryState(0, {}), expected_revision=0, proposal=proposal, authorization=authorization)
    service = SkillRegistryRollbackService()
    proof = service.prepare(rollback_id="rollback:1", transaction=transaction, evidence_id="e:failure")
    restored = service.apply(transaction.after_state, expected_revision=1, proof=proof, previous_entry=None)
    assert proposal.skill_id not in restored.entries
    assert restored.revision == 2


def test_rollback_fails_closed_if_current_entry_changed() -> None:
    proposal, authorization = objects()
    transaction = SkillRegistryTransactionService().apply(SkillRegistryState(0, {}), expected_revision=0, proposal=proposal, authorization=authorization)
    proof = SkillRegistryRollbackService().prepare(rollback_id="r", transaction=transaction, evidence_id="e")
    altered = dict(transaction.after_state.entries)
    altered[proposal.skill_id] = type(altered[proposal.skill_id])(proposal.skill_id, "other", "b" * 64, "other-auth")
    with pytest.raises(ValueError, match="no longer matches"):
        SkillRegistryRollbackService().apply(SkillRegistryState(1, altered), expected_revision=1, proof=proof, previous_entry=None)
