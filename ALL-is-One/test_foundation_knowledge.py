from copy import deepcopy
import json
from pathlib import Path

import pytest

from Core.foundation_knowledge import (
    FoundationKnowledgeDomain,
    FoundationKnowledgePack,
)


PACK = Path(__file__).parent / "Knowledge" / "foundation_knowledge_21_2a.json"


def payload() -> dict[str, object]:
    return json.loads(PACK.read_text(encoding="utf-8"))


def test_foundation_pack_loads_as_read_only_bilingual_knowledge() -> None:
    pack = FoundationKnowledgePack.load(PACK)

    assert pack.schema == FoundationKnowledgePack.SCHEMA
    assert len(pack.items) == 8
    assert len(pack.by_domain(FoundationKnowledgeDomain.SELF_AND_SYSTEM)) == 4
    assert len(pack.by_domain(FoundationKnowledgeDomain.EPISTEMICS)) == 4
    assert pack.diagnostic()["read_only"] is True
    assert pack.diagnostic()["grants_authority"] is False
    with pytest.raises(TypeError):
        pack.items[0].statement["hu"] = "átírva"


def test_foundation_pack_rejects_duplicate_ids() -> None:
    value = payload()
    value["items"].append(deepcopy(value["items"][0]))

    with pytest.raises(ValueError, match="identifiers must be unique"):
        FoundationKnowledgePack.from_mapping(value)


@pytest.mark.parametrize(
    "target",
    ["constitution", "identity_kernel", "policy", "permission", "approval", "canonical_memory", "execution", "unknown_future_authority"],
)
def test_foundation_knowledge_cannot_grant_authority(target: str) -> None:
    value = payload()
    value["items"][0]["authority_targets"] = [target]

    with pytest.raises(ValueError, match="cannot grant authority"):
        FoundationKnowledgePack.from_mapping(value)


def test_foundation_pack_requires_hu_and_en_statements() -> None:
    value = payload()
    del value["items"][0]["statement"]["en"]

    with pytest.raises(ValueError, match="hu/en"):
        FoundationKnowledgePack.from_mapping(value)


def test_foundation_pack_requires_limitations_and_source() -> None:
    value = payload()
    value["items"][0]["limitations"] = []
    with pytest.raises(ValueError, match="cannot be empty"):
        FoundationKnowledgePack.from_mapping(value)

    value = payload()
    value["items"][0]["source_reference"] = ""
    with pytest.raises(ValueError, match="source_reference"):
        FoundationKnowledgePack.from_mapping(value)


def test_diagnostic_does_not_expose_statement_text() -> None:
    pack = FoundationKnowledgePack.load(PACK)
    diagnostic = dict(pack.items[0].diagnostic())

    assert "Az ALL-is-One" not in repr(diagnostic)
    assert diagnostic["languages"] == ("en", "hu")


def test_all_pack_source_references_resolve_inside_project() -> None:
    project_root = Path(__file__).parent.parent
    pack = FoundationKnowledgePack.load(PACK)

    assert all((project_root / item.source_reference).is_file() for item in pack.items)
