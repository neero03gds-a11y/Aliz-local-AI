"""Short-lived, one-use local payloads for content-bearing file operations."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class FileWritePayloadReference:
    id: str
    target_path: str
    sha256: str
    byte_count: int
    expires_at: datetime


@dataclass(frozen=True, slots=True)
class _StoredFileWritePayload:
    reference: FileWritePayloadReference
    owner_id: str
    text: str


class FileWritePayloadService:
    """Keep text out of decisions and audits until one approved execution."""

    DEFAULT_TTL = timedelta(minutes=5)
    DEFAULT_MAX_BYTES = 1_048_576

    def __init__(
        self,
        *,
        ttl: timedelta | None = None,
        max_bytes: int = DEFAULT_MAX_BYTES,
    ) -> None:
        self._ttl = ttl or self.DEFAULT_TTL
        self._max_bytes = max_bytes
        if self._ttl <= timedelta(0) or self._max_bytes <= 0:
            raise ValueError("File payload limits must be positive.")
        self._stored: dict[str, _StoredFileWritePayload] = {}
        self._consumed: set[str] = set()

    def stage(
        self,
        *,
        target_path: str,
        owner_id: str,
        text: str,
        now: datetime | None = None,
    ) -> FileWritePayloadReference:
        if not target_path.strip() or not owner_id.strip():
            raise ValueError("A file payload requires a target and owner.")
        encoded = text.encode("utf-8")
        if len(encoded) > self._max_bytes:
            raise ValueError("The file payload exceeds the configured byte limit.")
        created_at = now or datetime.now(timezone.utc)
        if created_at.tzinfo is None:
            raise ValueError("File payload time must be timezone-aware.")
        reference = FileWritePayloadReference(
            str(uuid4()),
            target_path,
            sha256(encoded).hexdigest(),
            len(encoded),
            created_at + self._ttl,
        )
        self._stored[reference.id] = _StoredFileWritePayload(reference, owner_id, text)
        return reference

    def consume(
        self,
        reference_id: str,
        *,
        owner_id: str,
        target_path: str,
        expected_sha256: str,
        expected_byte_count: int,
        now: datetime | None = None,
    ) -> str:
        if reference_id in self._consumed:
            raise ValueError("The file payload was already consumed.")
        stored = self._stored.get(reference_id)
        if stored is None:
            raise ValueError("The file payload is not available.")
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("File payload time must be timezone-aware.")
        reference = stored.reference
        if moment >= reference.expires_at:
            self._stored.pop(reference_id, None)
            raise ValueError("The file payload expired.")
        if stored.owner_id != owner_id:
            raise ValueError("The file payload belongs to a different identity.")
        if reference.target_path != target_path:
            raise ValueError("The file payload target does not match the approved action.")
        if reference.sha256 != expected_sha256 or reference.byte_count != expected_byte_count:
            raise ValueError("The file payload evidence does not match the approved action.")
        self._consumed.add(reference_id)
        self._stored.pop(reference_id, None)
        return stored.text
