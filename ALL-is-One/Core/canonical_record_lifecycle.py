"""Review-only lifecycle proposals for canonical Memory and Knowledge."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, replace
from datetime import datetime
from enum import StrEnum
from types import MappingProxyType
from uuid import uuid4

from Core.canonical_learning_intake import APPROVED_LEARNING_SCHEMA
from Core.records import KnowledgeRecord, MemoryRecord, RecordStore


class CanonicalLifecycleAction(StrEnum):
    REVISE = "revise"
    REVOKE = "revoke"
    DELETE = "delete"
    CHANGE_EXPIRY = "change_expiry"


@dataclass(frozen=True, slots=True)
class CanonicalRecordLifecycleProposal:
    record_id: str
    requester_id: str
    action: CanonicalLifecycleAction
    replacement_value: object | None = None
    expires_at: datetime | None = None
    proposal_id: str = ""
    approved_by: str | None = None

    def __post_init__(self) -> None:
        if not self.record_id.strip() or not self.requester_id.strip():
            raise ValueError("Canonical lifecycle proposals require record and requester ids.")
        if self.action is CanonicalLifecycleAction.REVISE and self.replacement_value is None:
            raise ValueError("A revision requires a replacement value.")
        if self.action is CanonicalLifecycleAction.CHANGE_EXPIRY and self.expires_at is None:
            raise ValueError("An expiry change requires a timezone-aware expiry.")
        if self.expires_at is not None and self.expires_at.tzinfo is None:
            raise ValueError("Canonical record expiry must be timezone-aware.")
        if not self.proposal_id:
            object.__setattr__(self, "proposal_id", str(uuid4()))
        elif not self.proposal_id.strip():
            raise ValueError("Canonical lifecycle proposal id cannot be blank.")
        if self.approved_by is not None and not self.approved_by.strip():
            raise ValueError("Canonical lifecycle reviewer id cannot be blank.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "proposal_id": self.proposal_id,
                "record_id": self.record_id,
                "action": self.action.value,
                "has_replacement": self.replacement_value is not None,
                "has_expiry": self.expires_at is not None,
                "requires_review": self.approved_by is None,
                "approved": self.approved_by is not None,
                "executed": False,
            }
        )


class CanonicalRecordLifecycleService:
    """Prepare changes; actual persistence/deletion remains a later approved path."""

    def __init__(self, records: RecordStore) -> None:
        self._records = records

    def propose(
        self,
        *,
        record_id: str,
        requester_id: str,
        action: CanonicalLifecycleAction,
        replacement_value: object | None = None,
        expires_at: datetime | None = None,
    ) -> CanonicalRecordLifecycleProposal:
        record = self._records.get(record_id, requester_id)
        if not isinstance(record, (MemoryRecord, KnowledgeRecord)):
            raise ValueError("Canonical lifecycle target is unavailable.")
        if record.metadata.owner_id != requester_id:
            raise ValueError("Only the canonical record owner can propose a lifecycle change.")
        if record.payload.get("schema") != APPROVED_LEARNING_SCHEMA:
            raise ValueError("Lifecycle proposals accept reviewed learning records only.")
        return CanonicalRecordLifecycleProposal(
            record_id,
            requester_id,
            action,
            replacement_value,
            expires_at,
        )

    def approve(
        self,
        proposal: CanonicalRecordLifecycleProposal,
        *,
        reviewer_id: str,
    ) -> CanonicalRecordLifecycleProposal:
        record = self._records.get(proposal.record_id, reviewer_id)
        if not isinstance(record, (MemoryRecord, KnowledgeRecord)):
            raise ValueError("Canonical lifecycle review target is unavailable.")
        if record.metadata.owner_id != reviewer_id or proposal.requester_id != reviewer_id:
            raise ValueError("Canonical lifecycle approval requires the record owner.")
        if proposal.approved_by is not None:
            raise ValueError("Canonical lifecycle proposal is already approved.")
        return replace(proposal, approved_by=reviewer_id)
