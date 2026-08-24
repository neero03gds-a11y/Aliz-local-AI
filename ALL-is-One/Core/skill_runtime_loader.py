"""Exact-digest trusted factory loader for reviewed Skills."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass

from Core.skill_registry_transaction import SkillRegistryState
from Core.skill_runtime import Skill, SkillRuntime


@dataclass(frozen=True, slots=True)
class TrustedSkillFactory:
    skill_id: str
    content_digest: str
    build: Callable[[], Skill]


class SkillRuntimeLoader:
    def load(
        self, state: SkillRegistryState, *, factories: Mapping[str, TrustedSkillFactory],
    ) -> SkillRuntime:
        skills: list[Skill] = []
        for skill_id, entry in sorted(state.entries.items()):
            factory = factories.get(skill_id)
            if factory is None:
                raise ValueError(f"No trusted factory exists for Skill {skill_id}.")
            if factory.skill_id != skill_id or factory.content_digest != entry.content_digest:
                raise ValueError("Trusted Skill factory does not match the exact Registry digest.")
            skill = factory.build()
            if skill.descriptor.id != skill_id:
                raise ValueError("Trusted Skill factory returned a different Skill identity.")
            skills.append(skill)
        return SkillRuntime(tuple(skills))
