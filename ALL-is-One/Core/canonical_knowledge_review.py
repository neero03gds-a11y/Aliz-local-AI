"""Presentation-neutral review view for canonical local knowledge."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType
from collections.abc import Mapping

from Core.canonical_learning_intake import APPROVED_LEARNING_SCHEMA
from Core.records import KnowledgeRecord, MemoryRecord, RecordStore


@dataclass(frozen=True, slots=True)
class CanonicalKnowledgeReviewView:
    record_id: str
    record_type: str
    subject_id: str
    predicate: str
    value: object
    source: str
    confidence: float
    created_at: datetime
    expires_at: datetime | None
    allowed_actions: tuple[str, ...] = ("revise", "revoke", "delete", "change_expiry")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": "canonical_knowledge_review.v1",
                "record_id": self.record_id,
                "record_type": self.record_type,
                "subject_id": self.subject_id,
                "predicate": self.predicate,
                "value": self.value,
                "source": self.source,
                "confidence": self.confidence,
                "created_at": self.created_at.isoformat(),
                "expires_at": self.expires_at.isoformat() if self.expires_at else None,
                "allowed_actions": self.allowed_actions,
            }
        )


class CanonicalKnowledgeReviewService:
    def __init__(self, records: RecordStore) -> None:
        self._records = records

    def view(self, record_id: str, *, requester_id: str) -> CanonicalKnowledgeReviewView:
        record = self._records.get(record_id, requester_id)
        if not isinstance(record, (MemoryRecord, KnowledgeRecord)):
            raise ValueError("Canonical knowledge review target is unavailable.")
        if record.payload.get("schema") != APPROVED_LEARNING_SCHEMA:
            raise ValueError("Canonical knowledge review accepts active reviewed learning only.")
        return CanonicalKnowledgeReviewView(
            record.metadata.id,
            record.metadata.record_type.value,
            str(record.payload["subject_id"]),
            str(record.payload["predicate"]),
            record.payload["value"],
            record.metadata.source,
            record.confidence if isinstance(record, KnowledgeRecord) else 1.0,
            record.metadata.created_at,
            record.metadata.expires_at,
        )
