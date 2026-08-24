from pathlib import Path

from Core.foundation_knowledge import FoundationKnowledgeDomain, FoundationKnowledgePack


ROOT = Path(__file__).parent
PACKS = tuple(ROOT / "Knowledge" / f"foundation_knowledge_21_2{suffix}.json" for suffix in ("k", "l", "m"))


def test_k_l_m_add_eighteen_unique_bilingual_concepts_with_resolved_sources() -> None:
    items = tuple(item for path in PACKS for item in FoundationKnowledgePack.load(path).items)
    assert len(items) == len({item.knowledge_id for item in items}) == 18
    assert {item.domain for item in items} == {
        FoundationKnowledgeDomain.WORLD, FoundationKnowledgeDomain.HUMAN,
        FoundationKnowledgeDomain.RELATIONSHIPS, FoundationKnowledgeDomain.SAFETY,
        FoundationKnowledgeDomain.COMPUTING, FoundationKnowledgeDomain.COMMUNICATION,
    }
    assert all((ROOT.parent / item.source_reference).is_file() for item in items)
