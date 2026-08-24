from pathlib import Path

from Core.foundation_knowledge import FoundationKnowledgeDomain, FoundationKnowledgePack


PACK = Path(__file__).parent / "Knowledge" / "foundation_knowledge_21_2b.json"


def test_second_foundation_pack_covers_remaining_six_domains() -> None:
    pack = FoundationKnowledgePack.load(PACK)
    expected = {
        FoundationKnowledgeDomain.WORLD, FoundationKnowledgeDomain.HUMAN,
        FoundationKnowledgeDomain.RELATIONSHIPS, FoundationKnowledgeDomain.SAFETY,
        FoundationKnowledgeDomain.COMPUTING, FoundationKnowledgeDomain.COMMUNICATION,
    }
    assert {item.domain for item in pack.items} == expected
    assert len(pack.items) == 6
    assert pack.diagnostic()["grants_authority"] is False


def test_second_pack_sources_resolve() -> None:
    project_root = Path(__file__).parent.parent
    pack = FoundationKnowledgePack.load(PACK)
    assert all((project_root / item.source_reference).is_file() for item in pack.items)
