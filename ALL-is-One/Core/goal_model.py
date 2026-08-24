"""Owner-bound and integrity-bound Goal Model for COGNITION 20.38."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class GoalAuthority(StrEnum):
    OWNER = "owner"
    SYSTEM_INTEGRITY = "system_integrity"


class GoalStatus(StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    BLOCKED = "blocked"
    COMPLETED = "completed"


@dataclass(frozen=True, slots=True)
class CognitiveGoal:
    goal_id: str
    description_key: str
    authority: GoalAuthority
    status: GoalStatus
    priority: float
    evidence_ids: tuple[str, ...]
    authority_reference: str

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.goal_id, self.description_key, self.authority_reference)):
            raise ValueError("Cognitive goals require identity, description and authority reference.")
        if not 0.0 <= self.priority <= 1.0:
            raise ValueError("Goal priority must be between 0 and 1.")
        if not self.evidence_ids or len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Goals require unique evidence references.")
        if self.authority is GoalAuthority.SYSTEM_INTEGRITY and not self.authority_reference.startswith("constitution:"):
            raise ValueError("System-integrity goals require a Constitution reference.")


@dataclass(frozen=True, slots=True)
class GoalSnapshot:
    goals: tuple[CognitiveGoal, ...]
    conflict_pairs: tuple[tuple[str, str], ...]

    MAX_GOALS = 16

    def __post_init__(self) -> None:
        if len(self.goals) > self.MAX_GOALS:
            raise ValueError("Goal limit exceeded.")
        ids = tuple(goal.goal_id for goal in self.goals)
        if len(set(ids)) != len(ids):
            raise ValueError("Goal identifiers must be unique.")
        known = set(ids)
        if any(left not in known or right not in known or left == right for left, right in self.conflict_pairs):
            raise ValueError("Goal conflicts must reference two distinct known goals.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "goal_count": len(self.goals),
                "active_count": sum(goal.status is GoalStatus.ACTIVE for goal in self.goals),
                "conflict_count": len(self.conflict_pairs),
                "authorities": tuple(sorted({goal.authority.value for goal in self.goals})),
                "self_generated_authority": False,
                "execution_enabled": False,
            }
        )


class GoalModelService:
    def build(
        self,
        goals: Iterable[CognitiveGoal],
        *,
        conflict_pairs: Iterable[tuple[str, str]] = (),
    ) -> GoalSnapshot:
        return GoalSnapshot(tuple(goals), tuple(conflict_pairs))
