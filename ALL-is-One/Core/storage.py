"""Platform-neutral persistent-record lifecycle service."""

from __future__ import annotations

import json
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from typing import Any, Protocol

from Core.records import (
    AccessScope,
    CoreRecord,
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)


class StorageStatus(StrEnum):
    UNINITIALIZED = "uninitialized"
    READY = "ready"
    PROTECTED = "protected"
    CLOSED = "closed"


class StorageError(RuntimeError):
    """Raised when Storage cannot safely complete an operation."""


class StorageProtectedError(StorageError):
    """Raised when a protected store rejects a state-changing operation."""


@dataclass(frozen=True, slots=True)
class StorageInfo:
    status: StorageStatus
    store_id: str | None = None
    reason: str | None = None
    created: bool = False


class StorageBackend(Protocol):
    """Opaque payload boundary implemented by a platform-specific adapter."""

    def open(self, *, create: bool) -> StorageInfo: ...

    def load_payload(self) -> bytes: ...

    def save_payload(self, payload: bytes) -> None: ...

    def close(self) -> None: ...

    @property
    def info(self) -> StorageInfo: ...


class StorageService:
    """Steward for persistent Core-record lifecycle, not a general file API."""

    def __init__(self, backend: StorageBackend) -> None:
        self._backend = backend
        self._records: dict[str, CoreRecord] = {}
        self._info = StorageInfo(StorageStatus.UNINITIALIZED)

    @property
    def info(self) -> StorageInfo:
        return self._info

    def open(self, *, create: bool = False, now: datetime | None = None) -> StorageInfo:
        self._info = self._backend.open(create=create)
        if self._info.status is not StorageStatus.READY:
            return self._info
        try:
            payload = self._backend.load_payload()
            self._records = _decode_records(payload)
            expired = self.purge_expired(now=now, persist=False)
            if self._info.created or expired:
                self._persist()
        except Exception as error:
            self._records.clear()
            self._info = StorageInfo(
                StorageStatus.PROTECTED,
                self._info.store_id,
                f"The encrypted store could not be verified: {error}",
            )
        return self._info

    def close(self) -> None:
        self._backend.close()
        self._records.clear()
        self._info = StorageInfo(StorageStatus.CLOSED, self._info.store_id)

    def save_record(self, record: CoreRecord) -> None:
        self._require_ready()
        _validate_persistent_record(record)
        if _is_expired(record, datetime.now(timezone.utc)):
            raise ValueError("Expired records cannot be saved to persistent storage.")
        self._records[record.metadata.id] = record
        self._persist()

    def load_record(self, record_id: str, *, now: datetime | None = None) -> CoreRecord | None:
        self._require_readable()
        record = self._records.get(record_id)
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Storage query time")
        if record is None or _is_expired(record, moment):
            return None
        return record

    def query(
        self, *, record_type: RecordType | None = None, now: datetime | None = None
    ) -> tuple[CoreRecord, ...]:
        self._require_readable()
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Storage query time")
        return tuple(
            record
            for record in self._records.values()
            if (record_type is None or record.metadata.record_type is record_type)
            and not _is_expired(record, moment)
        )

    def delete_record(self, record_id: str) -> bool:
        self._require_ready()
        if record_id not in self._records:
            return False
        del self._records[record_id]
        self._persist()
        return True

    def purge_expired(
        self, *, now: datetime | None = None, persist: bool = True
    ) -> tuple[str, ...]:
        self._require_readable()
        moment = now or datetime.now(timezone.utc)
        _validate_time(moment, "Storage expiry time")
        expired = tuple(
            record_id
            for record_id, record in self._records.items()
            if _is_expired(record, moment)
        )
        if expired:
            if persist:
                self._require_ready()
            for record_id in expired:
                del self._records[record_id]
            if persist:
                self._persist()
        return expired

    def restore_records(self) -> tuple[CoreRecord, ...]:
        """Return verified stored records for a Core-controlled restoration path."""
        return self.query()

    def _persist(self) -> None:
        self._require_ready()
        try:
            self._backend.save_payload(_encode_records(self._records.values()))
        except Exception as error:
            self._info = StorageInfo(
                StorageStatus.PROTECTED,
                self._info.store_id,
                f"The encrypted store could not be written safely: {error}",
            )
            raise StorageProtectedError(self._info.reason) from error

    def _require_readable(self) -> None:
        if self._info.status is StorageStatus.PROTECTED:
            raise StorageProtectedError(self._info.reason or "Storage is in protected mode.")
        if self._info.status is not StorageStatus.READY:
            raise StorageError(f"Storage is not readable in {self._info.status.value} state.")

    def _require_ready(self) -> None:
        self._require_readable()


def _validate_persistent_record(record: CoreRecord) -> None:
    if record.metadata.retention is Retention.SESSION:
        raise ValueError("Session records must not be persisted.")
    if record.metadata.retention is Retention.TEMPORARY and record.metadata.expires_at is None:
        raise ValueError("Temporary persistent records require an expiry time.")


def _is_expired(record: CoreRecord, moment: datetime) -> bool:
    expires_at = record.metadata.expires_at
    return expires_at is not None and moment >= expires_at


def _encode_records(records: Iterable[CoreRecord]) -> bytes:
    document = {"records": [_record_to_document(record) for record in records]}
    try:
        return json.dumps(document, sort_keys=True, separators=(",", ":")).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise ValueError("Persistent record payloads must be JSON serializable.") from error


def _decode_records(payload: bytes) -> dict[str, CoreRecord]:
    try:
        document = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValueError("The decrypted store payload is not valid JSON.") from error
    if not isinstance(document, dict) or not isinstance(document.get("records"), list):
        raise ValueError("The decrypted store payload has an invalid record document.")
    records = tuple(_record_from_document(item) for item in document["records"])
    ids = [record.metadata.id for record in records]
    if len(ids) != len(set(ids)):
        raise ValueError("The decrypted store contains duplicate record identifiers.")
    return {record.metadata.id: record for record in records}


def _record_to_document(record: CoreRecord) -> dict[str, Any]:
    metadata = record.metadata
    document: dict[str, Any] = {
        "metadata": {
            "record_type": metadata.record_type.value,
            "owner_id": metadata.owner_id,
            "source": metadata.source,
            "sensitivity": metadata.sensitivity.value,
            "retention": metadata.retention.value,
            "access_scope": metadata.access_scope.value,
            "expires_at": _time_to_text(metadata.expires_at),
            "id": metadata.id,
            "created_at": _time_to_text(metadata.created_at),
            "provenance": {
                "source": metadata.provenance.source,
                "origin_id": metadata.provenance.origin_id,
                "path": list(metadata.provenance.path),
            },
        },
        "payload": dict(record.payload),
    }
    if isinstance(record, StateRecord):
        document.update(observed_at=_time_to_text(record.observed_at), valid_until=_time_to_text(record.valid_until))
    elif isinstance(record, MemoryRecord):
        document.update(event_time=_time_to_text(record.event_time))
    else:
        document.update(
            source_reference=record.source_reference,
            reviewed_at=_time_to_text(record.reviewed_at),
            confidence=record.confidence,
        )
    return document


def _record_from_document(document: Any) -> CoreRecord:
    if not isinstance(document, dict) or not isinstance(document.get("metadata"), dict):
        raise ValueError("A persistent record document is invalid.")
    values = document["metadata"]
    provenance_values = values.get("provenance")
    if not isinstance(provenance_values, dict) or not isinstance(document.get("payload"), dict):
        raise ValueError("A persistent record document is incomplete.")
    metadata = RecordMetadata(
        record_type=RecordType(values["record_type"]),
        owner_id=values["owner_id"],
        source=values["source"],
        sensitivity=Sensitivity(values["sensitivity"]),
        retention=Retention(values["retention"]),
        access_scope=AccessScope(values["access_scope"]),
        expires_at=_text_to_time(values.get("expires_at")),
        id=values["id"],
        created_at=_text_to_time(values["created_at"], required=True),
        provenance=Provenance(
            provenance_values["source"],
            provenance_values.get("origin_id"),
            tuple(provenance_values.get("path", ())),
        ),
    )
    payload = document["payload"]
    if metadata.record_type is RecordType.STATE:
        return StateRecord(
            metadata, payload, _text_to_time(document["observed_at"], required=True), _text_to_time(document.get("valid_until"))
        )
    if metadata.record_type is RecordType.MEMORY:
        return MemoryRecord(metadata, payload, _text_to_time(document["event_time"], required=True))
    return KnowledgeRecord(
        metadata,
        payload,
        document["source_reference"],
        _text_to_time(document.get("reviewed_at")),
        float(document.get("confidence", 1.0)),
    )


def _time_to_text(moment: datetime | None) -> str | None:
    return None if moment is None else moment.isoformat()


def _text_to_time(value: Any, *, required: bool = False) -> datetime | None:
    if value is None and not required:
        return None
    if not isinstance(value, str):
        raise ValueError("Persistent record timestamps must be ISO-8601 strings.")
    moment = datetime.fromisoformat(value)
    _validate_time(moment, "Persistent record time")
    return moment


def _validate_time(moment: datetime, label: str) -> None:
    if moment.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
