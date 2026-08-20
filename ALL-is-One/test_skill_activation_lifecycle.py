import pytest

from Core.skill_activation_lifecycle import SkillActivationLifecycleService
from Core.skill_registry_rollback import SkillRegistryRollbackService
from Core.skill_registry_storage import SkillRegistryStorage
from Core.skill_runtime_loader import TrustedSkillFactory
from Core.skill_runtime import SkillDescriptor
from test_skill_registry_transaction import objects
from test_skill_runtime_loader import ExampleSkill


def test_activation_persists_and_rollback_restores_exact_state(tmp_path) -> None:
    proposal, authorization = objects()
    path = tmp_path / "registry.json"
    factories = {proposal.skill_id: TrustedSkillFactory(
        proposal.skill_id, proposal.content_digest,
        lambda: ExampleSkill(SkillDescriptor(proposal.skill_id, "Open", "Open application")),
    )}
    service = SkillActivationLifecycleService()
    activated = service.activate(path, proposal=proposal, authorization=authorization, factories=factories)
    assert SkillRegistryStorage().load(path).revision == 1
    assert activated.runtime.descriptors()[0].id == proposal.skill_id
    proof_source = type("ProofSource", (), {
        "after_state": activated.state, "skill_id": proposal.skill_id,
        "previous_entry": activated.previous_entry,
    })()
    proof = SkillRegistryRollbackService().prepare(rollback_id="rollback:1", transaction=proof_source, evidence_id="e:1")
    rolled_back = service.rollback(path, proof=proof, previous_entry=None, factories={})
    assert rolled_back.state.revision == 2
    assert not rolled_back.runtime.descriptors()


def test_failed_runtime_load_does_not_commit_registry(tmp_path) -> None:
    proposal, authorization = objects()
    path = tmp_path / "registry.json"
    with pytest.raises(ValueError, match="No trusted factory"):
        SkillActivationLifecycleService().activate(path, proposal=proposal, authorization=authorization, factories={})
    assert SkillRegistryStorage().load(path).revision == 0
