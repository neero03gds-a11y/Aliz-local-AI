import os

import pytest

from Core.skill_registry_storage import SkillRegistryStorage
from Core.skill_registry_transaction import SkillRegistryEntry, SkillRegistryState


def test_storage_roundtrip_is_revision_bound(tmp_path) -> None:
    path = tmp_path / "registry.json"
    state = SkillRegistryState(1, {"skill:test": SkillRegistryEntry("skill:test", "1.0.0", "a" * 64, "auth:1")}, ("auth:1",))
    storage = SkillRegistryStorage()
    storage.commit(path, state, expected_revision=0)
    assert storage.load(path) == state
    assert path.stat().st_mode & 0o777 == 0o600
    with pytest.raises(ValueError, match="revision conflict"):
        storage.commit(path, SkillRegistryState(2, state.entries), expected_revision=0)


def test_storage_rejects_symlink(tmp_path) -> None:
    real = tmp_path / "real.json"
    real.write_text("{}", encoding="utf-8")
    link = tmp_path / "registry.json"
    os.symlink(real, link)
    with pytest.raises(ValueError, match="non-symlink"):
        SkillRegistryStorage().load(link)
