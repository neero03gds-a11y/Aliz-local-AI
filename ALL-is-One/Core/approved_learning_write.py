"""Explicit canonical record write path for reviewed learning proposals."""

from __future__ import annotations

from datetime import timezone
from enum import StrEnum

from Core.Identity.identity import IdentityRegistry, UserRole
from Core.learning_canonicalization import (
    LearningProposal,
    LearningProposalReview,
    LearningProposalStatus,
)
from Core.records import (
    AccessScope,
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordStore,
    RecordType,
    Retention,
    Sensitivity,
)
from Core.storage import StorageService
from Core.canonical_learning_intake import APPROVED_LEARNING_SCHEMA


class LearningRecordTarget(StrEnum):
    MEMORY = "memory"
    KNOWLEDGE = "knowledge"


class ApprovedLearningWriteService:
    def __init__(
        self,
        identities: IdentityRegistry,
        records: RecordStore,
        storage: StorageService | None = None,
    ) -> None:
        self._identities = identities
        self._records = records
        self._storage = storage
        self._consumed_reviews: set[str] = set()

    def write(
        self,
        proposal: LearningProposal,
        review: LearningProposalReview,
        *,
        target: LearningRecordTarget,
    ) -> MemoryRecord | KnowledgeRecord:
        if review.proposal_id != proposal.proposal_id:
            raise ValueError("Learning review does not belong to the proposal.")
        if review.status is not LearningProposalStatus.ACCEPTED_FOR_CANONICALIZATION:
            raise ValueError("Only an accepted learning review can enter the canonical write path.")
        if proposal.requires_independent_verification:
            raise ValueError("Learning still requires independent verification.")
        if review.review_id in self._consumed_reviews:
            raise ValueError("A learning review can be consumed only once.")
        reviewer = self._identities.get(review.reviewer_id)
        if reviewer is None or reviewer.role not in {UserRole.OWNER, UserRole.AUTHORIZED_ADULT}:
            raise ValueError("Canonical learning requires an authorised reviewer identity.")

        metadata = RecordMetadata(
            RecordType.MEMORY
            if target is LearningRecordTarget.MEMORY
            else RecordType.KNOWLEDGE,
            reviewer.id,
            "core.cognition.learning",
            Sensitivity.PERSONAL,
            Retention.UNTIL_DELETED,
            Provenance(
                "core.cognition.learning",
                proposal.proposal_id,
                ("cognition", "learning_review", review.review_id),
            ),
            AccessScope.PRIVATE,
            created_at=review.reviewed_at,
        )
        payload = {
            "schema": APPROVED_LEARNING_SCHEMA,
            "subject_id": proposal.candidate.subject_id,
            "predicate": proposal.candidate.predicate,
            "value": proposal.candidate.value,
        }
        if target is LearningRecordTarget.MEMORY:
            record: MemoryRecord | KnowledgeRecord = MemoryRecord(
                metadata, payload, review.reviewed_at.astimezone(timezone.utc)
            )
        else:
            record = KnowledgeRecord(
                metadata,
                payload,
                source_reference=f"cognition://learning/{proposal.proposal_id}",
                reviewed_at=review.reviewed_at,
                confidence=proposal.confidence,
            )
        if self._storage is not None:
            self._storage.save_record(record)
        self._records.add(record)
        self._consumed_reviews.add(review.review_id)
        return record
