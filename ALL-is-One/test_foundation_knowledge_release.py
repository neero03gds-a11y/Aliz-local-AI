from pathlib import Path

import pytest

from Core.foundation_knowledge_release import FoundationKnowledgeReleaseService


ROOT = Path(__file__).parent / "Knowledge"
PACKS = tuple(ROOT / f"foundation_knowledge_21_2{suffix}.json" for suffix in ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j"))


def test_release_binds_exact_bilingual_packs_to_sha256() -> None:
    release = FoundationKnowledgeReleaseService().bind("knowledge:alpha:1", PACKS)
    assert release.item_count == 62
    assert len(release.pack_digests) == 10
    assert all(len(item) == 64 for item in release.pack_digests)
    assert release.diagnostic()["read_only"] is True
    assert release.diagnostic()["release_accepted"] is False


def test_release_rejects_duplicate_knowledge_ids() -> None:
    with pytest.raises(ValueError, match="duplicate knowledge"):
        FoundationKnowledgeReleaseService().bind("knowledge:bad", (PACKS[0], PACKS[0]))
