"""Transactional execution for reviewed canonical-record lifecycle proposals."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from collections.abc import Mapping

from Core.canonical_learning_intake import APPROVED_LEARNING_SCHEMA
from Core.canonical_record_lifecycle import (
    CanonicalLifecycleAction,
    CanonicalRecordLifecycleProposal,
)
from Core.records import (
    CoreRecord,
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordStore,
)
from Core.storage import StorageService


REVOKED_LEARNING_SCHEMA = "revoked_learning.v1"


class CanonicalLifecycleExecutionStatus(StrEnum):
    COMPLETED = "completed"
    ROLLED_BACK = "rolled_back"


@dataclass(frozen=True, slots=True)
class CanonicalLifecycleExecutionResult:
    status: CanonicalLifecycleExecutionStatus
    action: CanonicalLifecycleAction
    previous_record_id: str
    resulting_record_id: str | None = None

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "action": self.action.value,
                "previous_record_id": self.previous_record_id,
                "resulting_record_id": self.resulting_record_id,
            }
        )


class CanonicalRecordLifecycleExecutionService:
    """Apply one already-reviewed proposal with rollback across both stores."""

    def __init__(self, records: RecordStore, storage: StorageService | None = None) -> None:
        self._records = records
        self._storage = storage
        self._consumed_proposals: set[str] = set()

    def execute(
        self, proposal: CanonicalRecordLifecycleProposal
    ) -> CanonicalLifecycleExecutionResult:
        if proposal.proposal_id in self._consumed_proposals:
            raise ValueError("A canonical lifecycle proposal can be executed only once.")
        if proposal.approved_by != proposal.requester_id:
            raise ValueError("Canonical lifecycle execution requires owner approval.")
        original = self._records.get(proposal.record_id, proposal.requester_id)
        if not isinstance(original, (MemoryRecord, KnowledgeRecord)):
            raise ValueError("Canonical lifecycle target is unavailable.")
        if original.metadata.owner_id != proposal.requester_id:
            raise ValueError("Only the record owner can execute its lifecycle proposal.")
        if original.payload.get("schema") != APPROVED_LEARNING_SCHEMA:
            raise ValueError("Lifecycle execution accepts active reviewed learning only.")

        replacement = self._replacement(original, proposal)
        try:
            if replacement is not None:
                if self._storage is not None:
                    self._storage.save_record(replacement)
                self._records.add(replacement)
            if self._storage is not None and not self._storage.delete_record(original.metadata.id):
                raise RuntimeError("Canonical source was missing from persistent Storage.")
            if not self._records.delete(original.metadata.id, proposal.requester_id):
                raise RuntimeError("Canonical source could not be removed from RecordStore.")
        except Exception:
            if replacement is not None:
                self._records.delete(replacement.metadata.id, proposal.requester_id)
                if self._storage is not None:
                    try:
                        self._storage.delete_record(replacement.metadata.id)
                    except Exception:
                        pass
            if self._storage is not None:
                try:
                    self._storage.save_record(original)
                except Exception:
                    pass
            raise

        self._consumed_proposals.add(proposal.proposal_id)
        return CanonicalLifecycleExecutionResult(
            CanonicalLifecycleExecutionStatus.COMPLETED,
            proposal.action,
            original.metadata.id,
            replacement.metadata.id if replacement else None,
        )

    def _replacement(
        self,
        original: MemoryRecord | KnowledgeRecord,
        proposal: CanonicalRecordLifecycleProposal,
    ) -> MemoryRecord | KnowledgeRecord | None:
        if proposal.action is CanonicalLifecycleAction.DELETE:
            return None
        now = datetime.now(timezone.utc)
        payload = dict(original.payload)
        if proposal.action is CanonicalLifecycleAction.REVISE:
            payload["value"] = proposal.replacement_value
        elif proposal.action is CanonicalLifecycleAction.REVOKE:
            payload = {
                "schema": REVOKED_LEARNING_SCHEMA,
                "revoked_record_id": original.metadata.id,
            }
        expires_at = (
            proposal.expires_at
            if proposal.action is CanonicalLifecycleAction.CHANGE_EXPIRY
            else original.metadata.expires_at
        )
        metadata = RecordMetadata(
            original.metadata.record_type,
            original.metadata.owner_id,
            "core.cognition.lifecycle",
            original.metadata.sensitivity,
            original.metadata.retention,
            Provenance(
                "core.cognition.lifecycle",
                original.metadata.id,
                (*original.metadata.provenance.path, proposal.proposal_id),
            ),
            original.metadata.access_scope,
            expires_at=expires_at,
            created_at=now,
        )
        if isinstance(original, MemoryRecord):
            return MemoryRecord(metadata, payload, original.event_time)
        return KnowledgeRecord(
            metadata,
            payload,
            source_reference=original.source_reference,
            reviewed_at=now,
            confidence=original.confidence,
        )
