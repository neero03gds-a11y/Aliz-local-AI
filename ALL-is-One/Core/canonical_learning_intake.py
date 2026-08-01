"""Explicit read path from reviewed canonical learning into Cognition."""

from __future__ import annotations

from collections.abc import Iterable

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.records import KnowledgeRecord, MemoryRecord, RecordStore


APPROVED_LEARNING_SCHEMA = "approved_learning.v1"


class CanonicalLearningIntakeService:
    """Read explicitly selected reviewed learning records as sourced statements.

    This boundary does not search all memory, infer new facts, call a provider or
    modify canonical state. RecordStore remains responsible for access control
    and retention checks.
    """

    def __init__(self, records: RecordStore) -> None:
        self._records = records

    def read(
        self,
        record_ids: Iterable[str],
        *,
        requester_id: str,
    ) -> tuple[CognitionStatement, ...]:
        if not requester_id.strip():
            raise ValueError("Canonical learning intake requires a requester identity.")
        identifiers = tuple(record_ids)
        if not identifiers or any(not identifier.strip() for identifier in identifiers):
            raise ValueError("Canonical learning intake requires explicit record identifiers.")
        if len(set(identifiers)) != len(identifiers):
            raise ValueError("Canonical learning record identifiers must be unique.")

        statements: list[CognitionStatement] = []
        for record_id in identifiers:
            record = self._records.get(record_id, requester_id)
            if record is None:
                raise ValueError(f"Canonical learning record is unavailable: {record_id}")
            statements.append(self._from_record(record))
        return tuple(statements)

    @staticmethod
    def _from_record(record: object) -> CognitionStatement:
        if not isinstance(record, (MemoryRecord, KnowledgeRecord)):
            raise ValueError("Only Memory or Knowledge can enter canonical learning intake.")
        payload = record.payload
        if payload.get("schema") != APPROVED_LEARNING_SCHEMA:
            raise ValueError("Record is not a reviewed ALL-is-One learning record.")
        subject_id = payload.get("subject_id")
        predicate = payload.get("predicate")
        if not isinstance(subject_id, str) or not subject_id.strip():
            raise ValueError("Canonical learning requires a subject identifier.")
        if not isinstance(predicate, str) or not predicate.strip():
            raise ValueError("Canonical learning requires a predicate.")
        if "value" not in payload:
            raise ValueError("Canonical learning requires a value.")

        if isinstance(record, KnowledgeRecord):
            source_kind = CognitionSourceKind.KNOWLEDGE_RECORD
            statement_kind = CognitionStatementKind.KNOWLEDGE_ASSERTION
            confidence = record.confidence
            observed_at = record.reviewed_at or record.metadata.created_at
            source_reference = record.source_reference
        else:
            source_kind = CognitionSourceKind.MEMORY_RECORD
            statement_kind = CognitionStatementKind.MEMORY
            confidence = 1.0
            observed_at = record.event_time
            source_reference = None

        evidence = CognitionEvidenceReference(
            source_kind,
            record.metadata.id,
            record.metadata.source,
            confidence,
            observed_at,
            source_reference=source_reference,
            valid_until=record.metadata.expires_at,
        )
        return CognitionStatement(
            statement_kind,
            CognitionTruthStatus.SOURCED,
            {predicate: payload["value"]},
            (evidence,),
            confidence,
            {
                "subject_id": subject_id,
                "record_type": record.metadata.record_type.value,
                "schema": APPROVED_LEARNING_SCHEMA,
            },
        )
