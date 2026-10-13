"""Non-canonical Memory candidate contracts."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


class MemoryKind(StrEnum):
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    PERSONAL = "personal"
    PROJECT = "project"
    RELATIONSHIP = "relationship"
    AUTOBIOGRAPHICAL = "autobiographical"


@dataclass(frozen=True, slots=True)
class MemoryCandidate:
    """A reviewable proposal, never a MemoryRecord or persistence request."""

    kind: MemoryKind
    owner_id: str
    source_reference: str
    summary: str
    candidate_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    canonical: bool = False
    persistent: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.kind, MemoryKind) or not self.candidate_id.strip():
            raise ValueError("Memory candidates require a declared kind and id.")
        if not self.owner_id.strip() or not self.source_reference.strip() or not self.summary.strip():
            raise ValueError("Memory candidates require owner, source and summary.")
        if self.created_at.tzinfo is None or self.canonical is not False or self.persistent is not False:
            raise ValueError("Memory candidates must remain transient and non-canonical.")
        object.__setattr__(self, "summary", self.summary.strip())

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "candidate_id": self.candidate_id,
                "kind": self.kind.value,
                "owner_id": self.owner_id,
                "source_reference": self.source_reference,
                "canonical": False,
                "persistent": False,
                "review_required": True,
            }
        )
