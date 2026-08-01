"""Structured, owner-scoped query over active reviewed local knowledge."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum

from Core.canonical_learning_intake import APPROVED_LEARNING_SCHEMA
from Core.canonical_source_selection import CanonicalSourceSelection
from Core.records import KnowledgeRecord, MemoryRecord, RecordStore, RecordType


class KnowledgeQuerySource(StrEnum):
    MEMORY = "memory"
    KNOWLEDGE = "knowledge"


@dataclass(frozen=True, slots=True)
class KnowledgeQuery:
    requester_id: str
    subject_id: str
    predicates: tuple[str, ...]
    source_types: tuple[KnowledgeQuerySource, ...] = (KnowledgeQuerySource.KNOWLEDGE,)
    as_of: datetime | None = None

    def __post_init__(self) -> None:
        if not self.requester_id.strip() or not self.subject_id.strip() or not self.predicates:
            raise ValueError("Knowledge queries require requester, subject and predicates.")
        if any(not item.strip() for item in self.predicates):
            raise ValueError("Knowledge query predicates cannot be blank.")
        if len(set(self.predicates)) != len(self.predicates) or len(set(self.source_types)) != len(self.source_types):
            raise ValueError("Knowledge query filters must be unique.")
        if not self.source_types:
            raise ValueError("Knowledge queries require at least one source type.")
        if self.as_of is not None and self.as_of.tzinfo is None:
            raise ValueError("Knowledge query time must be timezone-aware.")


class KnowledgeQueryService:
    def __init__(self, records: RecordStore) -> None:
        self._records = records

    def select(self, query: KnowledgeQuery) -> CanonicalSourceSelection:
        moment = query.as_of or datetime.now(timezone.utc)
        selected: list[str] = []
        for source_type in query.source_types:
            record_type = (
                RecordType.MEMORY
                if source_type is KnowledgeQuerySource.MEMORY
                else RecordType.KNOWLEDGE
            )
            for record in self._records.query(
                query.requester_id,
                record_type=record_type,
                now=moment,
            ):
                if not isinstance(record, (MemoryRecord, KnowledgeRecord)):
                    continue
                if record.payload.get("schema") != APPROVED_LEARNING_SCHEMA:
                    continue
                if record.payload.get("subject_id") != query.subject_id:
                    continue
                if record.payload.get("predicate") not in query.predicates:
                    continue
                selected.append(record.metadata.id)
        if not selected:
            raise ValueError("No active canonical knowledge matches the query.")
        return CanonicalSourceSelection(
            query.requester_id,
            tuple(selected),
            query.predicates,
        )
