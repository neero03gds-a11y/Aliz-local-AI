"""Encrypted, owner-controlled persistence for Core security settings."""

from __future__ import annotations

from datetime import datetime, timezone

from Core.Identity.identity import UserIdentity
from Core.records import (
    AccessScope,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)
from Core.security_configuration import SecurityExperienceProfile, SecuritySettings
from Core.storage import StorageService, StorageStatus


class SecuritySettingsStorageService:
    """Persist one explicit owner configuration through the encrypted Store.

    This service stores settings only.  It never requests authentication,
    changes macOS preferences, or weakens a setting by itself.
    """

    _RECORD_ID = "all-is-one.security-settings.v1"
    _SOURCE = "security.configuration"
    _SCHEMA_VERSION = 1

    def __init__(self, storage: StorageService) -> None:
        self._storage = storage

    def load(self, owner: UserIdentity) -> SecuritySettings | None:
        """Return a verified saved configuration for exactly this owner."""
        info = self._storage.info
        if info.status is StorageStatus.UNINITIALIZED:
            info = self._storage.open(create=False)
        if info.status is StorageStatus.UNINITIALIZED:
            return None
        if info.status is not StorageStatus.READY:
            raise RuntimeError(info.reason or f"The security settings store is {info.status.value}.")
        record = self._storage.load_record(self._RECORD_ID)
        if record is None:
            return None
        if not isinstance(record, StateRecord) or record.metadata.source != self._SOURCE:
            raise ValueError("The saved security settings have an invalid source or record type.")
        if record.metadata.owner_id != owner.id:
            raise ValueError("The saved security settings belong to another ALL-is-One owner.")
        payload = record.payload
        if payload.get("schema_version") != self._SCHEMA_VERSION:
            raise ValueError("The saved security settings version is unsupported.")
        profile = payload.get("profile")
        confirmation_seconds = payload.get("high_risk_confirmation_seconds")
        fresh_authentication_seconds = payload.get("fresh_authentication_seconds")
        medium_owner_session = payload.get("allow_active_owner_session_for_medium")
        if (
            not isinstance(profile, str)
            or not isinstance(confirmation_seconds, int)
            or not isinstance(fresh_authentication_seconds, int)
            or not isinstance(medium_owner_session, bool)
        ):
            raise ValueError("The saved security settings are incomplete.")
        try:
            experience_profile = SecurityExperienceProfile(profile)
        except ValueError as error:
            raise ValueError("The saved security settings profile is unsupported.") from error
        return SecuritySettings(
            experience_profile,
            high_risk_confirmation_seconds=confirmation_seconds,
            fresh_authentication_seconds=fresh_authentication_seconds,
            allow_active_owner_session_for_medium=medium_owner_session,
        )

    def save(self, owner: UserIdentity, settings: SecuritySettings) -> SecuritySettings:
        """Overwrite only this owner's explicit, validated settings record."""
        if owner.role.value != "owner":
            raise ValueError("Only the configured ALL-is-One owner can save security settings.")
        info = self._storage.info
        if info.status is StorageStatus.UNINITIALIZED:
            info = self._storage.open(create=False)
        if info.status is not StorageStatus.READY:
            raise RuntimeError(info.reason or "The encrypted local store is unavailable.")
        existing = self._storage.load_record(self._RECORD_ID)
        if existing is not None and existing.metadata.owner_id != owner.id:
            raise RuntimeError("Security settings for a different owner cannot be overwritten.")
        now = datetime.now(timezone.utc)
        self._storage.save_record(
            StateRecord(
                RecordMetadata(
                    record_type=RecordType.STATE,
                    owner_id=owner.id,
                    source=self._SOURCE,
                    sensitivity=Sensitivity.PERSONAL,
                    retention=Retention.UNTIL_DELETED,
                    access_scope=AccessScope.PRIVATE,
                    provenance=Provenance(self._SOURCE, path=("owner", "security_settings")),
                    id=self._RECORD_ID,
                    created_at=now,
                ),
                {"schema_version": self._SCHEMA_VERSION, **settings.describe()},
                now,
            )
        )
        return settings
