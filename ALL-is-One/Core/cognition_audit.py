"""Payload-free cognition audit event contract for Cognition 20.18."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4


class CognitionAuditEventKind(StrEnum):
    LOCAL_RESPONSE = "local_response"
    CLARIFICATION_REQUESTED = "clarification_requested"
    PROVIDER_HANDOFF = "provider_handoff"
    PROVIDER_RESULT_INGESTED = "provider_result_ingested"
    LEARNING_PROPOSED = "learning_proposed"
    LEARNING_REVIEWED = "learning_reviewed"


@dataclass(frozen=True, slots=True)
class CognitionAuditEvent:
    kind: CognitionAuditEventKind
    subject_reference: str
    related_ids: tuple[str, ...]
    event_id: str = field(default_factory=lambda: str(uuid4()))
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.subject_reference.strip() or not self.event_id.strip():
            raise ValueError("Cognition audit events require references and an id.")
        if self.occurred_at.tzinfo is None:
            raise ValueError("Cognition audit time must be timezone-aware.")
        if len(set(self.related_ids)) != len(self.related_ids):
            raise ValueError("Cognition audit related identifiers must be unique.")
        if any(not item.strip() for item in self.related_ids):
            raise ValueError("Cognition audit related identifiers cannot be blank.")

    @property
    def contains_payload(self) -> bool:
        return False
