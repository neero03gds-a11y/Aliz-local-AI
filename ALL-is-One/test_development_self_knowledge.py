import json
from pathlib import Path

from Core.capability_maturity import CapabilityMaturityRegistry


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
    assert "full_conversation" in policy["forbidden_payloads"]
