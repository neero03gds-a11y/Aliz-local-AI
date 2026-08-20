from pathlib import Path

import pytest

from Core.birth_state import BirthStateLoader


ROOT = Path(__file__).parent
PACK_A = ROOT / "Knowledge" / "foundation_knowledge_21_2a.json"
PACK_B = ROOT / "Knowledge" / "foundation_knowledge_21_2b.json"


def test_birth_state_loads_verified_read_only_packs() -> None:
    snapshot = BirthStateLoader().load((PACK_A, PACK_B))
    assert snapshot.item_count == 14
    assert snapshot.pack_ids == ("foundation-knowledge-21.2a", "foundation-knowledge-21.2b")
    assert snapshot.diagnostic()["read_only"] is True
    assert snapshot.diagnostic()["execution_enabled"] is False


def test_birth_state_rejects_duplicate_packs() -> None:
    with pytest.raises(ValueError, match="pack identifiers must be unique"):
        BirthStateLoader().load((PACK_A, PACK_A))
