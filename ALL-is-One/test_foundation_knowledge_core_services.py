from pathlib import Path

from Core.birth_state import BirthStateLoader
from Core.foundation_knowledge_catalog import FoundationKnowledgeCatalogService
from Core.foundation_knowledge_cognition import FoundationKnowledgeCognitionBridge
from Core.foundation_knowledge_dashboard import FoundationKnowledgeDashboardSnapshotService
from Core.foundation_knowledge_release import FoundationKnowledgeReleaseService
from Core.foundation_knowledge_response import FoundationKnowledgeResponseService
from Core.foundation_knowledge_service import FoundationKnowledgeService


ROOT = Path(__file__).parent / "Knowledge"
PACKS = tuple(ROOT / f"foundation_knowledge_21_2{suffix}.json" for suffix in "abcdefghijklm")


def services():
    catalog = FoundationKnowledgeCatalogService().build(PACKS)
    return catalog, FoundationKnowledgeService(catalog)


def test_query_cognition_and_local_response_preserve_source() -> None:
    _, service = services()
    item = service.get("communication-clarify-before-action")
    assert item is not None
    statement = FoundationKnowledgeCognitionBridge().statement(item, locale="hu")
    assert statement.evidence[0].source_reference == item.source_reference
    response = FoundationKnowledgeResponseService(service).respond(item.knowledge_id, locale="hu")
    assert response.used_provider is False
    assert "Ellenőrzött tény" in response.text


def test_dashboard_snapshot_is_localized_bounded_and_payload_free() -> None:
    catalog, _ = services()
    release = FoundationKnowledgeReleaseService().bind("knowledge:alpha:minimum", PACKS)
    birth = BirthStateLoader().load(PACKS)
    snapshot = FoundationKnowledgeDashboardSnapshotService().build(
        catalog, release, birth, integrity_verified=True, locale="hu",
    )
    assert snapshot["item_count"] == 80
    assert snapshot["contains_payload"] is False
    assert snapshot["grants_authority"] is False
    assert snapshot["personal_acceptance"] is False
    assert "statement" not in str(snapshot).casefold()
