"""Persistent local-owner bootstrap built on the encrypted Storage boundary.

This module deliberately persists only the minimum non-secret owner identity
needed to reconstruct the Core's local ownership model after a restart.  It
does not read a macOS account, collect a password or biometric data, or claim
that an owner has been platform-authenticated.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum

from Core.Identity.identity import IdentityRegistry, UserIdentity, UserRole
from Core.Identity.security import SecurityFoundation
from Core.records import (
    AccessScope,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)
from Core.storage import StorageService, StorageStatus


class LocalOwnerStatus(StrEnum):
    """Truthful status of the persistent local-owner bootstrap."""

    UNINITIALIZED = "uninitialized"
    READY = "ready"
    PROTECTED = "protected"
    INVALID = "invalid"


@dataclass(frozen=True, slots=True)
class LocalOwnerRuntime:
    """The reconstructed owner-bound services used to compose the Core."""

    status: LocalOwnerStatus
    identities: IdentityRegistry
    security: SecurityFoundation
    reason: str | None = None

    @property
    def is_ready(self) -> bool:
        return self.status is LocalOwnerStatus.READY


class LocalOwnerIdentityService:
    """Create once and restore a single local ALL-is-One owner identity.

    Storage remains the persistence owner.  This service only maps one
    well-defined StateRecord to the runtime IdentityRegistry and non-secret
    SecurityFoundation contracts.
    """

    _RECORD_ID = "all-is-one.local-owner.v1"
    _SOURCE = "security.local_owner_identity"
    _SCHEMA_VERSION = 1

    def __init__(self, storage: StorageService) -> None:
        self._storage = storage

    def load(self) -> LocalOwnerRuntime:
        """Open an existing store and restore its verified owner record only."""
        info = self._storage.open(create=False)
        if info.status is StorageStatus.UNINITIALIZED:
            return self._unconfigured(LocalOwnerStatus.UNINITIALIZED)
        if info.status is StorageStatus.PROTECTED:
            return self._unconfigured(LocalOwnerStatus.PROTECTED, info.reason)
        if info.status is not StorageStatus.READY:
            return self._unconfigured(LocalOwnerStatus.INVALID, f"Unexpected storage state: {info.status.value}.")
        try:
            record = self._owner_record()
            if record is None:
                return self._unconfigured(LocalOwnerStatus.UNINITIALIZED)
            owner = self._owner_from_record(record)
        except ValueError as error:
            return self._unconfigured(LocalOwnerStatus.INVALID, str(error))
        identities = IdentityRegistry(owner=owner)
        return LocalOwnerRuntime(
            LocalOwnerStatus.READY,
            identities,
            SecurityFoundation.initialize(owner.id),
        )

    def initialize(self, display_name: str) -> LocalOwnerRuntime:
        """Explicitly create the encrypted store and one immutable owner record."""
        normalized_name = display_name.strip()
        if not normalized_name:
            raise ValueError("A local owner name is required.")
        info = self._storage.open(create=True)
        if info.status is StorageStatus.PROTECTED:
            raise RuntimeError(info.reason or "The encrypted local store is protected.")
        if info.status is not StorageStatus.READY:
            raise RuntimeError(f"The encrypted local store is unavailable: {info.status.value}.")
        if self._owner_record() is not None:
            raise RuntimeError("A local owner identity is already configured.")
        identities = IdentityRegistry.initialize_owner(normalized_name)
        owner = identities.owner
        now = datetime.now(timezone.utc)
        record = StateRecord(
            RecordMetadata(
                record_type=RecordType.STATE,
                owner_id=owner.id,
                source=self._SOURCE,
                sensitivity=Sensitivity.PERSONAL,
                retention=Retention.UNTIL_DELETED,
                access_scope=AccessScope.PRIVATE,
                provenance=Provenance(self._SOURCE, path=("owner", "bootstrap")),
                id=self._RECORD_ID,
                created_at=now,
            ),
            {
                "schema_version": self._SCHEMA_VERSION,
                "owner_id": owner.id,
                "display_name": owner.display_name,
                "role": owner.role.value,
            },
            now,
        )
        self._storage.save_record(record)
        return LocalOwnerRuntime(
            LocalOwnerStatus.READY,
            identities,
            SecurityFoundation.initialize(owner.id),
        )

    def _owner_record(self) -> StateRecord | None:
        record = self._storage.load_record(self._RECORD_ID)
        if record is None:
            return None
        if not isinstance(record, StateRecord):
            raise ValueError("The local owner record has an invalid record type.")
        if record.metadata.source != self._SOURCE:
            raise ValueError("The local owner record has an unknown source.")
        return record

    def _owner_from_record(self, record: StateRecord) -> UserIdentity:
        payload = record.payload
        if payload.get("schema_version") != self._SCHEMA_VERSION:
            raise ValueError("The local owner record version is unsupported.")
        owner_id = payload.get("owner_id")
        display_name = payload.get("display_name")
        role = payload.get("role")
        if not isinstance(owner_id, str) or not owner_id.strip():
            raise ValueError("The local owner record has no valid owner identifier.")
        if owner_id != record.metadata.owner_id:
            raise ValueError("The local owner record owner identifier does not match its metadata.")
        if not isinstance(display_name, str) or not display_name.strip():
            raise ValueError("The local owner record has no valid display name.")
        if role != UserRole.OWNER.value:
            raise ValueError("The local owner record does not describe an owner.")
        return UserIdentity(owner_id, display_name, UserRole.OWNER)

    @staticmethod
    def _unconfigured(status: LocalOwnerStatus, reason: str | None = None) -> LocalOwnerRuntime:
        return LocalOwnerRuntime(
            status,
            IdentityRegistry.unconfigured(),
            SecurityFoundation.unconfigured(),
            reason,
        )
