"""Explicit, capability-checked runtime for trusted Core Skills."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping, Protocol
from uuid import uuid4

if TYPE_CHECKING:
    from Core.runtime import CoreRuntime


class SkillStatus(StrEnum):
    SUCCESS = "success"
    SKILL_NOT_FOUND = "skill_not_found"
    CAPABILITY_UNAVAILABLE = "capability_unavailable"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class SkillDescriptor:
    id: str
    name: str
    description: str
    required_capabilities: tuple[str, ...] = ()
    read_only: bool = True

    def __post_init__(self) -> None:
        if not self.id.strip() or not self.name.strip() or not self.description.strip():
            raise ValueError("Skill descriptors require an id, name and description.")
        if any(not capability.strip() for capability in self.required_capabilities):
            raise ValueError("Skill capability requirements cannot be empty.")
        if not self.read_only:
            raise ValueError("The first Skill Runtime supports read-only Skills only.")


@dataclass(frozen=True, slots=True)
class SkillRequest:
    skill_id: str
    source: str = "user"
    parameters: Mapping[str, str] = field(default_factory=dict)
    id: str = field(default_factory=lambda: str(uuid4()))
    requested_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.skill_id.strip() or not self.source.strip():
            raise ValueError("Skill requests require a skill id and source.")
        if self.requested_at.tzinfo is None:
            raise ValueError("Skill request times must be timezone-aware.")
        if any(not key.strip() or not value.strip() for key, value in self.parameters.items()):
            raise ValueError("Skill request parameters require non-empty string keys and values.")
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))


@dataclass(frozen=True, slots=True)
class SkillResult:
    request_id: str
    skill_id: str
    status: SkillStatus
    completed_at: datetime
    payload: Mapping[str, object] = field(default_factory=dict)
    reason: str | None = None

    def __post_init__(self) -> None:
        if self.completed_at.tzinfo is None:
            raise ValueError("Skill result times must be timezone-aware.")
        object.__setattr__(self, "payload", MappingProxyType(dict(self.payload)))


class Skill(Protocol):
    @property
    def descriptor(self) -> SkillDescriptor: ...

    def execute(self, runtime: "CoreRuntime", request: SkillRequest) -> SkillResult: ...


class SkillRuntime:
    """Run explicitly composed, trusted read-only Skills without plugin loading."""

    def __init__(self, skills: tuple[Skill, ...] = ()) -> None:
        self._skills = {skill.descriptor.id: skill for skill in skills}
        if len(self._skills) != len(skills):
            raise ValueError("Skill identifiers must be unique.")

    def descriptors(self) -> tuple[SkillDescriptor, ...]:
        return tuple(skill.descriptor for skill in self._skills.values())

    def execute(self, runtime: "CoreRuntime", request: SkillRequest) -> SkillResult:
        skill = self._skills.get(request.skill_id)
        if skill is None:
            return self._failure(request, SkillStatus.SKILL_NOT_FOUND)
        unavailable = tuple(
            capability
            for capability in skill.descriptor.required_capabilities
            if not runtime.capabilities.is_available(capability)
        )
        if unavailable:
            return self._failure(
                request,
                SkillStatus.CAPABILITY_UNAVAILABLE,
                {"unavailable_capabilities": unavailable},
            )
        try:
            result = skill.execute(runtime, request)
        except Exception:
            return self._failure(request, SkillStatus.FAILED)
        if result.request_id != request.id or result.skill_id != request.skill_id:
            return self._failure(request, SkillStatus.FAILED)
        return result

    @staticmethod
    def _failure(
        request: SkillRequest,
        status: SkillStatus,
        payload: Mapping[str, object] | None = None,
    ) -> SkillResult:
        return SkillResult(
            request.id,
            request.skill_id,
            status,
            datetime.now(timezone.utc),
            payload or {},
            reason=status.value,
        )
