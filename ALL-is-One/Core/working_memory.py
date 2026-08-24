"""Bounded, session-scoped Working Memory for COGNITION 20.31.

This is an immutable cognitive scratchpad.  It is not persistent Memory,
canonical Knowledge, approval, Policy state or an executable plan.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType

from Core.cognition_evidence import CognitionStatement


class WorkingMemoryRole(StrEnum):
    ACTIVE_GOAL = "active_goal"
    RELEVANT_FACT = "relevant_fact"
    OPTION = "option"
    CONFLICT = "conflict"
    OPEN_QUESTION = "open_question"


@dataclass(frozen=True, slots=True)
class WorkingMemoryItem:
    role: WorkingMemoryRole
    statement: CognitionStatement
    relevance: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.relevance <= 1.0:
            raise ValueError("Working Memory relevance must be between 0 and 1.")


@dataclass(frozen=True, slots=True)
class WorkingMemorySnapshot:
    session_id: str
    revision: int
    items: tuple[WorkingMemoryItem, ...]
    created_at: datetime
    expires_at: datetime

    MAX_ITEMS = 32

    def __post_init__(self) -> None:
        if not self.session_id.strip():
            raise ValueError("Working Memory requires a session id.")
        if self.revision < 1:
            raise ValueError("Working Memory revision must be positive.")
        _validate_time(self.created_at, "Working Memory creation")
        _validate_time(self.expires_at, "Working Memory expiry")
        if self.expires_at <= self.created_at:
            raise ValueError("Working Memory expiry must follow creation.")
        if len(self.items) > self.MAX_ITEMS:
            raise ValueError("Working Memory item limit exceeded.")
        if sum(item.role is WorkingMemoryRole.ACTIVE_GOAL for item in self.items) > 1:
            raise ValueError("Working Memory can contain at most one active goal.")
        statement_ids = tuple(item.statement.statement_id for item in self.items)
        if len(set(statement_ids)) != len(statement_ids):
            raise ValueError("Working Memory statements must be unique.")

    def is_current_at(self, moment: datetime) -> bool:
        _validate_time(moment, "Working Memory query")
        return self.created_at <= moment <= self.expires_at

    def by_role(self, role: WorkingMemoryRole) -> tuple[WorkingMemoryItem, ...]:
        return tuple(item for item in self.items if item.role is role)

    def diagnostic(self) -> Mapping[str, object]:
        counts = {
            role.value: len(self.by_role(role))
            for role in WorkingMemoryRole
        }
        return MappingProxyType(
            {
                "session_id": self.session_id,
                "revision": self.revision,
                "item_count": len(self.items),
                "role_counts": MappingProxyType(counts),
                "statement_ids": tuple(item.statement.statement_id for item in self.items),
                "created_at": self.created_at.isoformat(),
                "expires_at": self.expires_at.isoformat(),
                "persistent": False,
                "canonical": False,
                "execution_enabled": False,
            }
        )


class WorkingMemoryService:
    """Build immutable revisions; never persists, executes or canonicalizes."""

    def build(
        self,
        *,
        session_id: str,
        items: Iterable[WorkingMemoryItem],
        created_at: datetime,
        expires_at: datetime,
        revision: int = 1,
    ) -> WorkingMemorySnapshot:
        return WorkingMemorySnapshot(
            session_id=session_id.strip(),
            revision=revision,
            items=tuple(items),
            created_at=created_at,
            expires_at=expires_at,
        )

    def revise(
        self,
        snapshot: WorkingMemorySnapshot,
        *,
        items: Iterable[WorkingMemoryItem],
        created_at: datetime,
        expires_at: datetime,
    ) -> WorkingMemorySnapshot:
        if created_at < snapshot.created_at:
            raise ValueError("Working Memory revisions cannot move backwards in time.")
        return self.build(
            session_id=snapshot.session_id,
            items=items,
            created_at=created_at,
            expires_at=expires_at,
            revision=snapshot.revision + 1,
        )


def _validate_time(moment: datetime, label: str) -> None:
    if moment.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
