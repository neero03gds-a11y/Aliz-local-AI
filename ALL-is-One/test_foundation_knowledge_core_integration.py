from pathlib import Path
from tempfile import TemporaryDirectory

from Core.birth_state import BirthStateLoader
from Core.core import Core
from Core.foundation_knowledge_catalog import FoundationKnowledgeCatalogService
from Core.foundation_knowledge_dashboard import FoundationKnowledgeDashboardSnapshotService
from Core.foundation_knowledge_release import FoundationKnowledgeReleaseService
from Core.foundation_knowledge_response import FoundationKnowledgeResponseService
from Core.foundation_knowledge_service import FoundationKnowledgeService
from test_core import FakePlatform, _constitution, _engine_runtime


ROOT = Path(__file__).parent / "Knowledge"
PACKS = tuple(ROOT / f"foundation_knowledge_21_2{suffix}.json" for suffix in "abcdefghijklm")


def configured_core(path: Path) -> Core:
    catalog = FoundationKnowledgeCatalogService().build(PACKS)
    knowledge = FoundationKnowledgeService(catalog)
    release = FoundationKnowledgeReleaseService().bind("knowledge:alpha:minimum", PACKS)
    birth = BirthStateLoader().load(PACKS)
    dashboard = FoundationKnowledgeDashboardSnapshotService().build(
        catalog, release, birth, integrity_verified=True, locale="hu",
    )
    return Core(
        constitution_path=_constitution(path), foundation_knowledge_service=knowledge,
        foundation_knowledge_response_service=FoundationKnowledgeResponseService(knowledge),
        foundation_knowledge_dashboard_snapshot=dashboard,
    )


def test_core_queries_and_responds_without_provider() -> None:
    with TemporaryDirectory() as directory:
        core = configured_core(Path(directory) / "constitution.md")
        core.start(_engine_runtime(FakePlatform()))
        assert core.describe_foundation_knowledge()["item_count"] == 80
        assert core.foundation_knowledge_statement("communication-clarify-before-action", locale="hu")
        response = core.respond_from_foundation_knowledge("communication-clarify-before-action", locale="hu")
        assert response.used_provider is False
        core.stop()


def test_dashboard_contains_bounded_foundation_knowledge_domain() -> None:
    with TemporaryDirectory() as directory:
        core = configured_core(Path(directory) / "constitution.md")
        core.start(_engine_runtime(FakePlatform()))
        domain = next(item for item in core.describe_dashboard()["domains"] if item["id"] == "foundation_knowledge")
        assert domain["origin"] == "live"
        assert domain["details"]["item_count"] == 80
        assert domain["details"]["contains_payload"] is False
        core.stop()


def test_core_routes_known_foundation_knowledge_through_local_cognition() -> None:
    with TemporaryDirectory() as directory:
        core = configured_core(Path(directory) / "constitution.md")
        core.start(_engine_runtime(FakePlatform()))
        result = core.route_foundation_knowledge_cognition(
            "communication-clarify-before-action", locale="hu",
        )
        assert result.local.is_locally_complete
        assert result.provenance is not None
        assert result.diagnostic()["provider_called"] is False
        core.stop()
