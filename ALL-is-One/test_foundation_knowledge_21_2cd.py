from pathlib import Path

from Core.foundation_knowledge import FoundationKnowledgeDomain, FoundationKnowledgePack


ROOT = Path(__file__).parent
PACKS = tuple(ROOT / "Knowledge" / f"foundation_knowledge_21_2{suffix}.json" for suffix in ("c", "d"))


def test_c_and_d_packs_cover_six_domains_without_duplicate_ids() -> None:
    packs = tuple(FoundationKnowledgePack.load(path) for path in PACKS)
    ids = tuple(item.knowledge_id for pack in packs for item in pack.items)
    assert len(ids) == 12
    assert len(set(ids)) == len(ids)
    assert {item.domain for pack in packs for item in pack.items} == {
        FoundationKnowledgeDomain.WORLD, FoundationKnowledgeDomain.HUMAN,
        FoundationKnowledgeDomain.RELATIONSHIPS, FoundationKnowledgeDomain.SAFETY,
        FoundationKnowledgeDomain.COMPUTING, FoundationKnowledgeDomain.COMMUNICATION,
    }


def test_c_and_d_sources_resolve() -> None:
    project_root = ROOT.parent
    for pack in (FoundationKnowledgePack.load(path) for path in PACKS):
        assert all((project_root / item.source_reference).is_file() for item in pack.items)
