"""In-memory State, Memory and Knowledge record contracts for the Core."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Any
from uuid import uuid4

from Core.Identity.identity import IdentityRegistry, UserRole


class RecordType(StrEnum):
    STATE = "state"
    MEMORY = "memory"
    KNOWLEDGE = "knowledge"


class Sensitivity(StrEnum):
    NORMAL = "normal"
    PERSONAL = "personal"
    CONFIDENTIAL = "confidential"


class Retention(StrEnum):
    SESSION = "session"
    TEMPORARY = "temporary"
    PERSISTENT = "persistent"
    UNTIL_DELETED = "until_deleted"


class AccessScope(StrEnum):
    PRIVATE = "private"
    SHARED = "shared"
    SYSTEM = "system"


@dataclass(frozen=True, slots=True)
class Provenance:
    """Minimal origin information; it is intentionally not a provenance graph."""

    source: str
    origin_id: str | None = None
    path: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.source.strip():
            raise ValueError("Provenance requires a source.")


@dataclass(frozen=True, slots=True)
class RecordMetadata:
    """Fields shared by every Core record."""

    record_type: RecordType
    owner_id: str
    source: str
    sensitivity: Sensitivity
    retention: Retention
    provenance: Provenance
    access_scope: AccessScope = AccessScope.PRIVATE
    expires_at: datetime | None = None
    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.owner_id.strip() or not self.source.strip():
            raise ValueError("Record metadata requires an owner and source.")
        if self.retention is Retention.TEMPORARY and self.expires_at is None:
            raise ValueError("Temporary records require an expiry time.")
        if self.expires_at is not None and self.expires_at.tzinfo is None:
            raise ValueError("Record expiry times must be timezone-aware.")
        _validate_time(self.created_at, "Record creation time")


@dataclass(frozen=True, slots=True)
class StateRecord:
    """A sourced observation, not a claim that the value remains true now."""

    metadata: RecordMetadata
    payload: Mapping[str, Any]
    observed_at: datetime
    valid_until: datetime | None = None

    def __post_init__(self) -> None:
        _validate_record_type(self.metadata, RecordType.STATE)
        _validate_time(self.observed_at, "State observations")
        if self.valid_until is not None:
            _validate_time(self.valid_until, "State validity")
            if self.valid_until < self.observed_at:
                raise ValueError("State validity cannot end before observation.")
        object.__setattr__(self, "payload", _freeze_mapping(self.payload))

    def is_current_at(self, moment: datetime) -> bool:
        _validate_time(moment, "State query time")
        return self.valid_until is None or moment <= self.valid_until


@dataclass(frozen=True, slots=True)
class MemoryRecord:
    """A past event or contextual memory tied to an owner and event time."""

    metadata: RecordMetadata
    payload: Mapping[str, Any]
    event_time: datetime

    def __post_init__(self) -> None:
        _validate_record_type(self.metadata, RecordType.MEMORY)
        _validate_time(self.event_time, "Memory event time")
        object.__setattr__(self, "payload", _freeze_mapping(self.payload))


@dataclass(frozen=True, slots=True)
class KnowledgeRecord:
    """A sourced general assertion with evidence confidence, not absolute truth."""

    metadata: RecordMetadata
    payload: Mapping[str, Any]
    source_reference: str
    reviewed_at: datetime | None = None
    confidence: float = 1.0

    def __post_init__(self) -> None:
        _validate_record_type(self.metadata, RecordType.KNOWLEDGE)
        if not self.source_reference.strip():
            raise ValueError("Knowledge requires a source reference.")
        if self.reviewed_at is not None:
            _validate_time(self.reviewed_at, "Knowledge review time")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Knowledge confidence must be between 0.0 and 1.0.")
        object.__setattr__(self, "payload", _freeze_mapping(self.payload))


CoreRecord = StateRecord | MemoryRecord | KnowledgeRecord


class RecordStore:
    """Non-persistent Core record store with minimal access and retention rules."""

    def __init__(self, identities: IdentityRegistry) -> None:
        self._identities = identities
        self._records: dict[str, CoreRecord] = {}

    def add(self, record: CoreRecord) -> None:
        if self._identities.get(record.metadata.owner_id) is None:
            raise ValueError("Records require a registered ALL-is-One owner identity.")
        if record.metadata.id in self._records:
            raise ValueError(f"A record already exists with id: {record.metadata.id}")
        self._records[record.metadata.id] = record

    def get(
        self, record_id: str, requester_id: str | None, *, now: datetime | None = None
    ) -> CoreRecord | None:
        record = self._records.get(record_id)
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Record query time")
        if (
            record is None
            or self._is_expired(record, moment)
            or not self._can_read(record, requester_id)
            or (isinstance(record, StateRecord) and not record.is_current_at(moment))
        ):
            return None
        return record

    def query(
        self,
        requester_id: str | None,
        *,
        record_type: RecordType | None = None,
        include_invalid_state: bool = False,
        now: datetime | None = None,
    ) -> tuple[CoreRecord, ...]:
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Record query time")
        return tuple(
            record
            for record in self._records.values()
            if (record_type is None or record.metadata.record_type is record_type)
            and not self._is_expired(record, moment)
            and self._can_read(record, requester_id)
            and (
                include_invalid_state
                or not isinstance(record, StateRecord)
                or record.is_current_at(moment)
            )
        )

    def delete(self, record_id: str, requester_id: str) -> bool:
        record = self._records.get(record_id)
        if record is None or record.metadata.owner_id != requester_id:
            return False
        del self._records[record_id]
        return True

    def purge_expired(self, *, now: datetime | None = None) -> tuple[str, ...]:
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Record expiry time")
        expired = tuple(
            record_id
            for record_id, record in self._records.items()
            if self._is_expired(record, moment)
        )
        for record_id in expired:
            del self._records[record_id]
        return expired

    def clear_session(self) -> tuple[str, ...]:
        session_ids = tuple(
            record_id
            for record_id, record in self._records.items()
            if record.metadata.retention is Retention.SESSION
        )
        for record_id in session_ids:
            del self._records[record_id]
        return session_ids

    @staticmethod
    def _is_expired(record: CoreRecord, moment: datetime | None) -> bool:
        expires_at = record.metadata.expires_at
        if expires_at is None:
            return False
        query_time = moment or datetime.now(timezone.utc)
        _validate_time(query_time, "Record expiry query time")
        return query_time >= expires_at

    def _can_read(self, record: CoreRecord, requester_id: str | None) -> bool:
        if requester_id is None:
            return False
        if record.metadata.access_scope is AccessScope.PRIVATE:
            return requester_id == record.metadata.owner_id
        if record.metadata.access_scope is AccessScope.SYSTEM:
            return requester_id == self._identities.owner.id if self._identities.is_configured else False
        requester = self._identities.get(requester_id)
        return requester is not None and requester.role is not UserRole.UNVERIFIED


def _validate_record_type(metadata: RecordMetadata, expected: RecordType) -> None:
    if metadata.record_type is not expected:
        raise ValueError(f"Expected {expected.value} metadata, got {metadata.record_type.value}.")


def _validate_time(moment: datetime, label: str) -> None:
    if moment.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")


def _freeze_mapping(value: Mapping[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))
