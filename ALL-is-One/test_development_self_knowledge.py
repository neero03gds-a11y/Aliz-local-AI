import json
from pathlib import Path

from Core.capability_maturity import CapabilityMaturityRegistry
from Core.development_self_knowledge import DevelopmentSelfKnowledgeService


APPLICATION_ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = APPLICATION_ROOT.parent
KNOWLEDGE_ROOT = APPLICATION_ROOT / "Knowledge" / "SystemDevelopment"


def test_development_self_knowledge_has_one_valid_maturity_registry() -> None:
    registry = CapabilityMaturityRegistry.load(KNOWLEDGE_ROOT / "capability_maturity.json")

    assert registry.get("developer-alpha.end-to-end") is not None
    assert registry.get("macos.finder.reveal") is not None


def test_development_self_knowledge_sources_exist_and_are_labelled() -> None:
    payload = json.loads((KNOWLEDGE_ROOT / "sources.json").read_text(encoding="utf-8"))

    assert payload["schema"] == "all-is-one.development-self-knowledge-sources.v1"
    assert payload["sources"]
    for source in payload["sources"]:
        assert source["authority"] in {"canonical", "documented", "reviewed", "release-artifact"}
        assert (PROJECT_ROOT / source["path"]).exists()


def test_experience_reflection_cannot_rewrite_governance_or_promote_itself() -> None:
    policy = json.loads(
        (KNOWLEDGE_ROOT / "experience_reflection_policy.json").read_text(encoding="utf-8")
    )

    assert policy["schema"] == "all-is-one.development-experience-reflection-policy.v1"
    assert policy["automatic_actions"] == {
        "change_constitution": False,
        "change_policy": False,
        "change_identity": False,
        "grant_permission": False,
        "promote_capability_maturity": False,
        "write_canonical_knowledge": False,
    }
    assert policy["immutable_foundation"] == {
        "constitution": "never_rewritable_by_system",
        "core_identity": "never_rewritable_by_system",
        "system_self_rewrite_forbidden": True,
        "authorized_user_derivative_creation_allowed": True,
        "canonical_root_replacement_forbidden": True,
    }
    assert policy["foundation_genesis"]["creation_mode"] == "immutable_canonical_genesis"
    assert policy["foundation_genesis"]["authorized_founder_authentication_required"] is True
    assert policy["foundation_genesis"]["permissioned_trust_ledger_documentation_required"] is True
    assert policy["foundation_genesis"]["activation_before_complete_evidence_forbidden"] is True
    assert policy["foundation_genesis"]["system_rewrite_after_activation_forbidden"] is True
    assert policy["foundation_genesis"]["enforcement_status"] == "planned_blocking_release_gate"
    assert policy["foundation_derivatives"] == {
        "multiple_authorized_derivatives_allowed": True,
        "fresh_authorized_user_authentication_required": True,
        "explicit_change_approval_required": True,
        "canonical_root_preserved": True,
        "previous_derivative_preserved": True,
        "previous_hash_link_required": True,
        "signed_derivative_hash_required": True,
        "permissioned_home_ledger_record_required": True,
        "home_ledger_validation_quorum": "2_of_3_authenticated_instances",
        "author_and_reason_record_required": True,
        "system_initiated_activation_forbidden": True,
        "network_validation_implies_adoption": False,
        "community_majority_can_replace_canonical_root": False,
        "local_owner_adoption_required": True,
        "full_content_publication_default": False,
        "enforcement_status": "planned_blocking_release_gate",
    }
    assert policy["reviewable_proposals"]["policy_change"] is True
    assert policy["reviewable_proposals"]["permission_change"] is True
    assert policy["reviewable_proposals"]["requires_authorized_user_decision"] is True
    assert policy["reviewable_proposals"]["self_granting_permission_forbidden"] is True
    assert policy["identity_growth"] == {
        "core_identity_rewrite": False,
        "self_knowledge_growth": True,
        "experience_growth": True,
        "relationship_knowledge_growth": True,
        "requires_canonical_review": True,
    }
    assert policy["identity_layers"]["developmental_self_model"] == {
        "authority": "sourced_reviewable_growth",
        "autonomous_write_allowed": False,
        "owner_authorized_workflow_write_allowed": True,
        "automatic_promotion_allowed": False,
    }
    assert "full_conversation" in policy["forbidden_payloads"]


def test_development_self_snapshot_is_bounded_evidence_based_and_stable() -> None:
    service = DevelopmentSelfKnowledgeService(PROJECT_ROOT, KNOWLEDGE_ROOT)

    first = service.inspect()
    second = service.inspect()

    assert first.schema == "all-is-one.development-self-knowledge-snapshot.v2"
    assert first.snapshot_id == second.snapshot_id
    assert first.automatic_governance_changes_allowed is False
    assert "developer-alpha.end-to-end" in first.readiness["integrated"]
    assert "developer-alpha.end-to-end" in first.evidence_status["independently_verified"]
    assert first.acceptance["record_count"] == 0
    assert first.acceptance["current_capability_count"] == 0
    assert first.acceptance["decision_counts"]["accepted"] == 0
    assert all(source.available for source in first.sources)
    assert all(not Path(source.path).is_absolute() for source in first.sources)


def test_development_self_snapshot_exposes_no_document_or_private_payload() -> None:
    snapshot = DevelopmentSelfKnowledgeService(PROJECT_ROOT, KNOWLEDGE_ROOT).inspect()
    encoded = json.dumps(dict(snapshot.describe()), ensure_ascii=False)

    assert "password" not in encoded.lower()
    assert "provider_key" not in encoded
    assert "full_conversation" not in encoded
    assert "purpose" in encoded
