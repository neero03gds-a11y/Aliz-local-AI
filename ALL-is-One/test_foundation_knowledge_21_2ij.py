from pathlib import Path

from Core.foundation_knowledge import FoundationKnowledgeDomain, FoundationKnowledgePack


ROOT = Path(__file__).parent
PACKS = tuple(ROOT / "Knowledge" / f"foundation_knowledge_21_2{suffix}.json" for suffix in ("i", "j"))


def test_i_and_j_packs_add_twelve_unique_bilingual_concepts() -> None:
    items = tuple(item for path in PACKS for item in FoundationKnowledgePack.load(path).items)
    assert len(items) == len({item.knowledge_id for item in items}) == 12
    assert {item.domain for item in items} == {
        FoundationKnowledgeDomain.WORLD, FoundationKnowledgeDomain.HUMAN,
        FoundationKnowledgeDomain.RELATIONSHIPS, FoundationKnowledgeDomain.SAFETY,
        FoundationKnowledgeDomain.COMPUTING, FoundationKnowledgeDomain.COMMUNICATION,
    }


def test_i_and_j_sources_resolve() -> None:
    project_root = ROOT.parent
    assert all((project_root / item.source_reference).is_file() for path in PACKS for item in FoundationKnowledgePack.load(path).items)
