"""Evidence boundary for future local cognition.

This module does not reason, learn, persist memory, call a provider or create
an operation.  It only preserves the distinction between sourced statements,
derived inferences, provider suggestions and learning proposals.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Any
from uuid import uuid4

from Core.records import KnowledgeRecord, MemoryRecord, StateRecord
from Core.task_context import TaskContextFact


class CognitionSourceKind(StrEnum):
    SELF_MODEL = "self_model"
    STATE_RECORD = "state_record"
    MEMORY_RECORD = "memory_record"
    KNOWLEDGE_RECORD = "knowledge_record"
    VERIFIED_CONTEXT = "verified_context"
    USER_STATEMENT = "user_statement"
    PROVIDER_OUTPUT = "provider_output"


class CognitionStatementKind(StrEnum):
    OBSERVATION = "observation"
    MEMORY = "memory"
    KNOWLEDGE_ASSERTION = "knowledge_assertion"
    CONTEXT_ASSERTION = "context_assertion"
    USER_STATEMENT = "user_statement"
    INFERENCE = "inference"
    PROVIDER_SUGGESTION = "provider_suggestion"
    LEARNING_PROPOSAL = "learning_proposal"


class CognitionTruthStatus(StrEnum):
    """Explicitly avoids treating evidence or generated text as absolute truth."""

    SOURCED = "sourced"
    DERIVED = "derived"
    UNTRUSTED = "untrusted"
    PROPOSED = "proposed"


@dataclass(frozen=True, slots=True)
class CognitionEvidenceReference:
    """A bounded reference to one source; it contains no source payload."""

    source_kind: CognitionSourceKind
    source_id: str
    source: str
    confidence: float
    observed_at: datetime
    source_reference: str | None = None
    valid_until: datetime | None = None
    evidence_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.source_id, self.source, self.evidence_id)):
            raise ValueError("Cognition evidence requires non-blank identifiers and source.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Cognition evidence confidence must be between 0.0 and 1.0.")
        _validate_time(self.observed_at, "Cognition evidence observation time")
        if self.valid_until is not None:
            _validate_time(self.valid_until, "Cognition evidence validity")
            if self.valid_until < self.observed_at:
                raise ValueError("Cognition evidence cannot expire before it was observed.")
        if self.source_kind is CognitionSourceKind.KNOWLEDGE_RECORD:
            if self.source_reference is None or not self.source_reference.strip():
                raise ValueError("Knowledge evidence requires a source reference.")
        elif self.source_reference is not None and not self.source_reference.strip():
            raise ValueError("An evidence source reference cannot be blank.")

    def is_current_at(self, moment: datetime) -> bool:
        _validate_time(moment, "Cognition evidence query time")
        return self.valid_until is None or moment <= self.valid_until

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "evidence_id": self.evidence_id,
                "source_kind": self.source_kind.value,
                "source_id": self.source_id,
                "source": self.source,
                "confidence": self.confidence,
                "observed_at": self.observed_at.isoformat(),
                "valid_until": self.valid_until.isoformat() if self.valid_until else None,
                "has_source_reference": self.source_reference is not None,
            }
        )


@dataclass(frozen=True, slots=True)
class CognitionStatement:
    """One labelled statement; never an approval, action or persisted truth."""

    kind: CognitionStatementKind
    truth_status: CognitionTruthStatus
    payload: Mapping[str, Any]
    evidence: tuple[CognitionEvidenceReference, ...]
    confidence: float
    metadata: Mapping[str, str] = field(default_factory=dict)
    statement_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.statement_id.strip():
            raise ValueError("A cognition statement requires an identifier.")
        if not self.payload or any(not str(key).strip() for key in self.payload):
            raise ValueError("A cognition statement requires a non-empty keyed payload.")
        if not self.evidence:
            raise ValueError("A cognition statement requires at least one evidence reference.")
        if len({item.evidence_id for item in self.evidence}) != len(self.evidence):
            raise ValueError("Cognition statement evidence references must be unique.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Cognition statement confidence must be between 0.0 and 1.0.")
        if self.confidence > min(item.confidence for item in self.evidence):
            raise ValueError("A cognition statement cannot exceed its weakest evidence confidence.")
        _validate_time(self.created_at, "Cognition statement creation time")
        expected_status = _TRUTH_STATUS_BY_KIND[self.kind]
        if self.truth_status is not expected_status:
            raise ValueError(f"{self.kind.value} requires truth status {expected_status.value}.")
        object.__setattr__(self, "payload", MappingProxyType(dict(self.payload)))
        if any(not str(key).strip() or not str(value).strip() for key, value in self.metadata.items()):
            raise ValueError("Cognition statement metadata requires non-blank strings.")
        object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    @property
    def is_canonical(self) -> bool:
        """Canonicalization belongs to Memory/Knowledge policy, never Cognition 20.0."""
        return False

    @property
    def requires_review_before_learning(self) -> bool:
        return self.kind is CognitionStatementKind.LEARNING_PROPOSAL

    def diagnostic(self) -> Mapping[str, object]:
        """Return structure without exposing statement or source payload values."""
        return MappingProxyType(
            {
                "statement_id": self.statement_id,
                "kind": self.kind.value,
                "truth_status": self.truth_status.value,
                "confidence": self.confidence,
                "evidence_count": len(self.evidence),
                "evidence_ids": tuple(item.evidence_id for item in self.evidence),
                "payload_keys": tuple(sorted(str(key) for key in self.payload)),
                "metadata_keys": tuple(sorted(str(key) for key in self.metadata)),
                "is_canonical": False,
                "requires_review_before_learning": self.requires_review_before_learning,
                "created_at": self.created_at.isoformat(),
            }
        )


_TRUTH_STATUS_BY_KIND = {
    CognitionStatementKind.OBSERVATION: CognitionTruthStatus.SOURCED,
    CognitionStatementKind.MEMORY: CognitionTruthStatus.SOURCED,
    CognitionStatementKind.KNOWLEDGE_ASSERTION: CognitionTruthStatus.SOURCED,
    CognitionStatementKind.CONTEXT_ASSERTION: CognitionTruthStatus.SOURCED,
    CognitionStatementKind.USER_STATEMENT: CognitionTruthStatus.UNTRUSTED,
    CognitionStatementKind.INFERENCE: CognitionTruthStatus.DERIVED,
    CognitionStatementKind.PROVIDER_SUGGESTION: CognitionTruthStatus.UNTRUSTED,
    CognitionStatementKind.LEARNING_PROPOSAL: CognitionTruthStatus.PROPOSED,
}


class CognitionEvidenceService:
    """Build labelled statements without inference, persistence or side effects."""

    def from_state(self, record: StateRecord) -> CognitionStatement:
        reference = CognitionEvidenceReference(
            CognitionSourceKind.STATE_RECORD,
            record.metadata.id,
            record.metadata.source,
            1.0,
            record.observed_at,
            valid_until=record.valid_until,
        )
        return self._sourced(CognitionStatementKind.OBSERVATION, record.payload, reference)

    def from_memory(self, record: MemoryRecord) -> CognitionStatement:
        reference = CognitionEvidenceReference(
            CognitionSourceKind.MEMORY_RECORD,
            record.metadata.id,
            record.metadata.source,
            1.0,
            record.event_time,
        )
        return self._sourced(CognitionStatementKind.MEMORY, record.payload, reference)

    def from_knowledge(self, record: KnowledgeRecord) -> CognitionStatement:
        reference = CognitionEvidenceReference(
            CognitionSourceKind.KNOWLEDGE_RECORD,
            record.metadata.id,
            record.metadata.source,
            record.confidence,
            record.reviewed_at or record.metadata.created_at,
            source_reference=record.source_reference,
        )
        return self._sourced(
            CognitionStatementKind.KNOWLEDGE_ASSERTION,
            record.payload,
            reference,
        )

    def from_context_fact(self, fact: TaskContextFact, *, task_id: str) -> CognitionStatement:
        if not task_id.strip():
            raise ValueError("Verified context cognition evidence requires a task id.")
        now = datetime.now(timezone.utc)
        reference = CognitionEvidenceReference(
            CognitionSourceKind.VERIFIED_CONTEXT,
            f"{task_id}:{fact.key}",
            fact.source,
            1.0,
            now,
        )
        return self._sourced(
            CognitionStatementKind.CONTEXT_ASSERTION,
            {fact.key: fact.value},
            reference,
        )

    def derive(
        self,
        *,
        kind: CognitionStatementKind,
        payload: Mapping[str, Any],
        evidence: tuple[CognitionEvidenceReference, ...],
        confidence: float,
        metadata: Mapping[str, str] | None = None,
    ) -> CognitionStatement:
        if kind not in {
            CognitionStatementKind.INFERENCE,
            CognitionStatementKind.PROVIDER_SUGGESTION,
            CognitionStatementKind.LEARNING_PROPOSAL,
        }:
            raise ValueError("derive() only accepts derived, provider or learning statements.")
        if kind is CognitionStatementKind.PROVIDER_SUGGESTION and not any(
            item.source_kind is CognitionSourceKind.PROVIDER_OUTPUT for item in evidence
        ):
            raise ValueError("A provider suggestion requires provider-output evidence.")
        return CognitionStatement(
            kind,
            _TRUTH_STATUS_BY_KIND[kind],
            payload,
            evidence,
            confidence,
            metadata or {},
        )

    @staticmethod
    def _sourced(
        kind: CognitionStatementKind,
        payload: Mapping[str, Any],
        reference: CognitionEvidenceReference,
    ) -> CognitionStatement:
        return CognitionStatement(
            kind,
            CognitionTruthStatus.SOURCED,
            payload,
            (reference,),
            reference.confidence,
        )


def _validate_time(value: datetime, label: str) -> None:
    if value.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
