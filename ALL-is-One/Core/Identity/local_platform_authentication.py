"""Owner-bound, platform-supplied local authentication context.

This module never collects a password, biometric template or account name.  A
platform adapter supplies an opaque principal identifier; an explicit binding
stored through Storage associates that identifier with the already configured
ALL-is-One owner.  Matching the active signed-in platform principal can only
produce LOW assurance.  Higher-risk operations still require a later, explicit
platform authentication mechanism.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum

from Core.Identity.identity import AssuranceLevel, AuthenticationContext, IdentityRegistry, UserIdentity
from Core.records import (
    AccessScope,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)
from Core.session_safety import SessionSafetyService, SessionSafetyState
from Core.storage import StorageService, StorageStatus


@dataclass(frozen=True, slots=True)
class LocalPlatformPrincipal:
    """An opaque stable principal identifier supplied by a Platform adapter."""

    platform_id: str
    principal_id: str
    source: str

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.platform_id, self.principal_id, self.source)):
            raise ValueError("A platform principal requires platform, identifier and source.")


@dataclass(frozen=True, slots=True)
class LocalPlatformOwnerBinding:
    """Non-secret owner-to-platform-principal binding restored from Storage."""

    owner_id: str
    platform_id: str
    principal_id: str


class LocalPlatformAuthenticationStatus(StrEnum):
    """Evidence-labelled availability of the derived local owner context."""

    OWNER_UNCONFIGURED = "owner_unconfigured"
    UNBOUND = "unbound"
    ACTIVE = "active"
    RESTRICTED = "restricted"
    SESSION_UNVERIFIED = "session_unverified"
    PRINCIPAL_MISMATCH = "principal_mismatch"
    PLATFORM_UNAVAILABLE = "platform_unavailable"
    INVALID = "invalid"


@dataclass(frozen=True, slots=True)
class LocalPlatformAuthenticationSnapshot:
    """A non-secret result; authentication is present only for a safe match."""

    status: LocalPlatformAuthenticationStatus
    reason: str
    observed_at: datetime
    authentication: AuthenticationContext | None = None

    @property
    def is_available(self) -> bool:
        return self.status is LocalPlatformAuthenticationStatus.ACTIVE


class LocalPlatformOwnerBindingService:
    """Persist one explicit opaque local-principal binding without owner mutation."""

    _RECORD_ID = "all-is-one.local-platform-owner-binding.v1"
    _SOURCE = "security.local_platform_authentication"
    _SCHEMA_VERSION = 1

    def __init__(self, storage: StorageService) -> None:
        self._storage = storage

    def load(self) -> LocalPlatformOwnerBinding | None:
        info = self._storage.open(create=False)
        if info.status is StorageStatus.UNINITIALIZED:
            return None
        if info.status is not StorageStatus.READY:
            raise RuntimeError(info.reason or f"The local binding store is {info.status.value}.")
        record = self._storage.load_record(self._RECORD_ID)
        if record is None:
            return None
        if not isinstance(record, StateRecord) or record.metadata.source != self._SOURCE:
            raise ValueError("The local platform owner binding has an invalid source or record type.")
        payload = record.payload
        if payload.get("schema_version") != self._SCHEMA_VERSION:
            raise ValueError("The local platform owner binding version is unsupported.")
        owner_id = payload.get("owner_id")
        platform_id = payload.get("platform_id")
        principal_id = payload.get("principal_id")
        if not all(isinstance(value, str) and value.strip() for value in (owner_id, platform_id, principal_id)):
            raise ValueError("The local platform owner binding is incomplete.")
        if owner_id != record.metadata.owner_id:
            raise ValueError("The local platform owner binding owner does not match its metadata.")
        return LocalPlatformOwnerBinding(owner_id, platform_id, principal_id)

    def bind(self, owner: UserIdentity, principal: LocalPlatformPrincipal) -> LocalPlatformOwnerBinding:
        """Create the one explicit binding; an existing different binding is immutable."""
        if owner.role.value != "owner":
            raise ValueError("Only the configured ALL-is-One owner can bind a local platform principal.")
        info = self._storage.open(create=False)
        if info.status is not StorageStatus.READY:
            raise RuntimeError(info.reason or "The encrypted local store is unavailable.")
        existing = self.load()
        candidate = LocalPlatformOwnerBinding(owner.id, principal.platform_id, principal.principal_id)
        if existing is not None:
            if existing == candidate:
                return existing
            raise RuntimeError("A different local platform owner binding is already configured.")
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
                    provenance=Provenance(self._SOURCE, path=("owner", "platform_binding")),
                    id=self._RECORD_ID,
                    created_at=now,
                ),
                {
                    "schema_version": self._SCHEMA_VERSION,
                    "owner_id": owner.id,
                    "platform_id": principal.platform_id,
                    "principal_id": principal.principal_id,
                },
                now,
            )
        )
        return candidate


class LocalPlatformAuthenticationService:
    """Derive LOW assurance only from a matching bound local platform principal."""

    def __init__(
        self,
        identities: IdentityRegistry,
        bindings: LocalPlatformOwnerBindingService,
        principal_reader: object,
        session_safety: SessionSafetyService,
    ) -> None:
        self._identities = identities
        self._bindings = bindings
        self._principal_reader = principal_reader
        self._session_safety = session_safety

    def inspect(self) -> LocalPlatformAuthenticationSnapshot:
        now = datetime.now(timezone.utc)
        if not self._identities.is_configured:
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.OWNER_UNCONFIGURED,
                "An ALL-is-One local owner must be configured first.", now,
            )
        try:
            binding = self._bindings.load()
        except (RuntimeError, ValueError) as error:
            return LocalPlatformAuthenticationSnapshot(LocalPlatformAuthenticationStatus.INVALID, str(error), now)
        if binding is None:
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.UNBOUND,
                "The local owner has not yet been explicitly bound to this platform account.", now,
            )
        if binding.owner_id != self._identities.owner.id:
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.INVALID,
                "The local platform binding belongs to a different ALL-is-One owner.", now,
            )
        session_state = self._session_safety.snapshot.state
        if session_state is SessionSafetyState.RESTRICTED:
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.RESTRICTED,
                "The ALL-is-One local session is restricted.", now,
            )
        if session_state is not SessionSafetyState.ACTIVE:
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.SESSION_UNVERIFIED,
                "The platform session is not yet verified as unlocked for ALL-is-One.", now,
            )
        try:
            principal = self._principal_reader.read()
        except (RuntimeError, ValueError) as error:
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.PLATFORM_UNAVAILABLE, str(error), now
            )
        if (principal.platform_id, principal.principal_id) != (binding.platform_id, binding.principal_id):
            return LocalPlatformAuthenticationSnapshot(
                LocalPlatformAuthenticationStatus.PRINCIPAL_MISMATCH,
                "The current platform principal does not match the explicitly bound ALL-is-One owner.", now,
            )
        detail = "The current signed-in platform principal matches the explicit local owner binding; assurance remains low."
        return LocalPlatformAuthenticationSnapshot(
            LocalPlatformAuthenticationStatus.ACTIVE,
            detail,
            now,
            AuthenticationContext(self._identities.owner.id, AssuranceLevel.LOW, f"{principal.platform_id}:local-owner"),
        )
