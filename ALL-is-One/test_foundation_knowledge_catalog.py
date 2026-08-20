from pathlib import Path

import pytest

from Core.foundation_knowledge import FoundationKnowledgeDomain
from Core.foundation_knowledge_catalog import FoundationKnowledgeCatalogService


ROOT = Path(__file__).parent / "Knowledge"
PACKS = tuple(ROOT / f"foundation_knowledge_21_2{suffix}.json" for suffix in "abcdefghijklm")


def test_catalog_reaches_minimum_and_is_queryable() -> None:
    catalog = FoundationKnowledgeCatalogService().build(PACKS)
    assert catalog.diagnostic()["item_count"] == 80
    assert catalog.diagnostic()["minimum_complete"] is True
    assert catalog.by_id("safety.unknown-denies-execution") is not None
    assert catalog.by_domain(FoundationKnowledgeDomain.COMPUTING)


def test_catalog_rejects_incomplete_release() -> None:
    with pytest.raises(ValueError, match="required minimum"):
        FoundationKnowledgeCatalogService().build(PACKS[:-1])
