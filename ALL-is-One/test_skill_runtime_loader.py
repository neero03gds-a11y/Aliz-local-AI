from dataclasses import dataclass

import pytest

from Core.skill_registry_transaction import SkillRegistryEntry, SkillRegistryState
from Core.skill_runtime import SkillDescriptor
from Core.skill_runtime_loader import SkillRuntimeLoader, TrustedSkillFactory


@dataclass(frozen=True)
class ExampleSkill:
    descriptor: SkillDescriptor

    def execute(self, runtime, request):  # pragma: no cover - loader test only
        raise NotImplementedError


def _factory(digest: str = "a" * 64) -> TrustedSkillFactory:
    return TrustedSkillFactory(
        "skill:test", digest,
        lambda: ExampleSkill(SkillDescriptor("skill:test", "Test", "Trusted test Skill")),
    )


def test_loader_requires_exact_trusted_digest_and_identity() -> None:
    state = SkillRegistryState(1, {"skill:test": SkillRegistryEntry("skill:test", "1.0.0", "a" * 64, "auth:1")})
    runtime = SkillRuntimeLoader().load(state, factories={"skill:test": _factory()})
    assert tuple(item.id for item in runtime.descriptors()) == ("skill:test",)
    with pytest.raises(ValueError, match="exact Registry digest"):
        SkillRuntimeLoader().load(state, factories={"skill:test": _factory("b" * 64)})
    with pytest.raises(ValueError, match="No trusted factory"):
        SkillRuntimeLoader().load(state, factories={})
