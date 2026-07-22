"""Non-secret Security Foundation contracts for later cryptographic work."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4


class OwnerTopology(StrEnum):
    SINGLE_OWNER = "single_owner"
    OWNER_GROUP_RESERVED = "owner_group_reserved"


class KeyRole(StrEnum):
    OWNER_ROOT = "owner_root"
    DEVICE = "device"
    DATA = "data"


class KeyLifecycleState(StrEnum):
    ACTIVE = "active"
    ROTATED = "rotated"
    REVOKED = "revoked"


class DeviceTrustState(StrEnum):
    TRUSTED = "trusted"
    PROTECTED = "protected"
    LOST = "lost"
    REVOKED = "revoked"


class RecoveryPlanStatus(StrEnum):
    NOT_CONFIGURED = "not_configured"
    CONFIGURED = "configured"
    VERIFIED = "verified"
    REVIEW_REQUIRED = "review_required"


class SecurityEvidenceKind(StrEnum):
    FOUNDATION_INITIALIZED = "foundation_initialized"
    DEVICE_REGISTERED = "device_registered"
    DEVICE_PROTECTED = "device_protected"
    DEVICE_LOST = "device_lost"
    DEVICE_REVOKED = "device_revoked"
    DEVICE_RETRUSTED = "device_retrusted"
    KEY_ROTATED = "key_rotated"
    RECOVERY_CONFIGURED = "recovery_configured"
    RECOVERY_VERIFIED = "recovery_verified"
    RECOVERY_REVIEW_REQUIRED = "recovery_review_required"


class SecurityStatus(StrEnum):
    PERMITTED = "permitted"
    SECURITY_SETUP_REQUIRED = "security_setup_required"
    DEVICE_TRUST_REQUIRED = "device_trust_required"
    DEVICE_NOT_TRUSTED = "device_not_trusted"


@dataclass(frozen=True, slots=True)
class KeyReference:
    """A lifecycle descriptor only; it never contains key material."""

    id: str
    role: KeyRole
    state: KeyLifecycleState
    holder_id: str | None
    replaces_key_id: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True, slots=True)
class TrustedDevice:
    """A device trust record, not a connection or a hardware attestation."""

    id: str
    key_reference_id: str
    state: DeviceTrustState
    registered_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True, slots=True)
class RecoveryPlan:
    """Recovery readiness metadata without contacts, phrases or key material."""

    status: RecoveryPlanStatus = RecoveryPlanStatus.NOT_CONFIGURED
    last_verified_at: datetime | None = None


@dataclass(frozen=True, slots=True)
class SecurityEvidence:
    """Structured, future-signable evidence for a security lifecycle event."""

    kind: SecurityEvidenceKind
    subject_id: str
    reason: str
    previous_evidence_id: str | None
    id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True, slots=True)
class SecurityDecision:
    status: SecurityStatus
    reason: str
    device: TrustedDevice | None = None


class SecurityFoundation:
    """In-memory trust and key-reference lifecycle; no cryptography is performed."""

    def __init__(
        self,
        owner_ids: tuple[str, ...] = (),
        *,
        topology: OwnerTopology = OwnerTopology.SINGLE_OWNER,
    ) -> None:
        if len(owner_ids) > 1:
            raise ValueError("Owner groups are reserved for a later Security Foundation sprint.")
        if any(not owner_id.strip() for owner_id in owner_ids):
            raise ValueError("Security Foundation owner identifiers cannot be empty.")
        self._owner_ids = owner_ids
        self._topology = topology
        self._keys: dict[str, KeyReference] = {}
        self._devices: dict[str, TrustedDevice] = {}
        self._recovery_plan = RecoveryPlan()
        self._evidence: list[SecurityEvidence] = []

    @classmethod
    def unconfigured(cls) -> "SecurityFoundation":
        return cls()

    @classmethod
    def initialize(cls, owner_id: str) -> "SecurityFoundation":
        if not owner_id.strip():
            raise ValueError("Security Foundation initialization requires an owner identity.")
        foundation = cls((owner_id,))
        root = foundation._new_key(KeyRole.OWNER_ROOT, holder_id=owner_id)
        foundation._append_evidence(
            SecurityEvidenceKind.FOUNDATION_INITIALIZED,
            root.id,
            "A non-secret owner root-key reference was initialized.",
        )
        return foundation

    @property
    def is_configured(self) -> bool:
        return bool(self._owner_ids)

    @property
    def owner_ids(self) -> tuple[str, ...]:
        return self._owner_ids

    @property
    def topology(self) -> OwnerTopology:
        return self._topology

    @property
    def recovery_plan(self) -> RecoveryPlan:
        return self._recovery_plan

    @property
    def evidence(self) -> tuple[SecurityEvidence, ...]:
        return tuple(self._evidence)

    @property
    def key_references(self) -> tuple[KeyReference, ...]:
        return tuple(self._keys.values())

    @property
    def devices(self) -> tuple[TrustedDevice, ...]:
        return tuple(self._devices.values())

    def register_device(self, device_id: str) -> TrustedDevice:
        self._require_configured()
        if not device_id.strip():
            raise ValueError("A device registration requires a device identifier.")
        if device_id in self._devices:
            raise ValueError("A revoked or existing device must be replaced by a new registration.")
        key = self._new_key(KeyRole.DEVICE, holder_id=device_id)
        device = TrustedDevice(device_id, key.id, DeviceTrustState.TRUSTED)
        self._devices[device.id] = device
        self._append_evidence(
            SecurityEvidenceKind.DEVICE_REGISTERED,
            device.id,
            "A new device trust reference was registered.",
        )
        return device

    def protect_device(self, device_id: str, reason: str) -> TrustedDevice:
        return self._transition_device(
            device_id,
            allowed_from=(DeviceTrustState.TRUSTED,),
            target=DeviceTrustState.PROTECTED,
            kind=SecurityEvidenceKind.DEVICE_PROTECTED,
            reason=reason,
        )

    def report_lost(self, device_id: str, reason: str) -> TrustedDevice:
        """Owner-driven loss report; no automatic loss detection is claimed."""
        return self._transition_device(
            device_id,
            allowed_from=(DeviceTrustState.TRUSTED, DeviceTrustState.PROTECTED),
            target=DeviceTrustState.LOST,
            kind=SecurityEvidenceKind.DEVICE_LOST,
            reason=reason,
        )

    def revoke_device(self, device_id: str, reason: str) -> TrustedDevice:
        return self._transition_device(
            device_id,
            allowed_from=(DeviceTrustState.TRUSTED, DeviceTrustState.PROTECTED, DeviceTrustState.LOST),
            target=DeviceTrustState.REVOKED,
            kind=SecurityEvidenceKind.DEVICE_REVOKED,
            reason=reason,
        )

    def restore_protected_device(self, device_id: str, reason: str) -> TrustedDevice:
        return self._transition_device(
            device_id,
            allowed_from=(DeviceTrustState.PROTECTED,),
            target=DeviceTrustState.TRUSTED,
            kind=SecurityEvidenceKind.DEVICE_RETRUSTED,
            reason=reason,
        )

    def rotate_key(self, key_id: str, reason: str) -> KeyReference:
        self._require_configured()
        if not reason.strip():
            raise ValueError("A key rotation requires a reason.")
        previous = self._keys.get(key_id)
        if previous is None or previous.state is not KeyLifecycleState.ACTIVE:
            raise ValueError("Only an active key reference can be rotated.")
        self._keys[key_id] = KeyReference(
            previous.id,
            previous.role,
            KeyLifecycleState.ROTATED,
            previous.holder_id,
            previous.replaces_key_id,
            previous.created_at,
        )
        replacement = self._new_key(previous.role, previous.holder_id, replaces_key_id=previous.id)
        self._append_evidence(SecurityEvidenceKind.KEY_ROTATED, replacement.id, reason)
        return replacement

    def configure_recovery_plan(self) -> RecoveryPlan:
        self._require_configured()
        self._recovery_plan = RecoveryPlan(RecoveryPlanStatus.CONFIGURED)
        self._append_evidence(
            SecurityEvidenceKind.RECOVERY_CONFIGURED,
            "recovery_plan",
            "Recovery plan structure was configured without recovery material.",
        )
        return self._recovery_plan

    def verify_recovery_plan(self, verified_at: datetime | None = None) -> RecoveryPlan:
        self._require_configured()
        if self._recovery_plan.status is RecoveryPlanStatus.NOT_CONFIGURED:
            raise RuntimeError("A recovery plan must be configured before verification.")
        moment = verified_at or datetime.now(timezone.utc)
        _validate_time(moment, "Recovery verification time")
        self._recovery_plan = RecoveryPlan(RecoveryPlanStatus.VERIFIED, moment)
        self._append_evidence(
            SecurityEvidenceKind.RECOVERY_VERIFIED,
            "recovery_plan",
            "Recovery plan metadata was verified.",
        )
        return self._recovery_plan

    def require_recovery_review(self) -> RecoveryPlan:
        self._require_configured()
        self._recovery_plan = RecoveryPlan(
            RecoveryPlanStatus.REVIEW_REQUIRED, self._recovery_plan.last_verified_at
        )
        self._append_evidence(
            SecurityEvidenceKind.RECOVERY_REVIEW_REQUIRED,
            "recovery_plan",
            "Recovery plan requires review.",
        )
        return self._recovery_plan

    def evaluate_sensitive_device(self, device_id: str | None) -> SecurityDecision:
        if not self.is_configured:
            return SecurityDecision(
                SecurityStatus.SECURITY_SETUP_REQUIRED,
                "Security Foundation setup is required for a sensitive proposal.",
            )
        if device_id is None:
            return SecurityDecision(
                SecurityStatus.DEVICE_TRUST_REQUIRED,
                "A trusted device reference is required for a sensitive proposal.",
            )
        device = self._devices.get(device_id)
        if device is None:
            return SecurityDecision(
                SecurityStatus.DEVICE_TRUST_REQUIRED,
                "The presented device is not registered in this trust foundation.",
            )
        if device.state is not DeviceTrustState.TRUSTED:
            return SecurityDecision(
                SecurityStatus.DEVICE_NOT_TRUSTED,
                f"The device is in {device.state.value} state and cannot handle sensitive proposals.",
                device,
            )
        return SecurityDecision(
            SecurityStatus.PERMITTED,
            "The presented device is trusted for sensitive proposal evaluation.",
            device,
        )

    def _new_key(
        self, role: KeyRole, holder_id: str | None, *, replaces_key_id: str | None = None
    ) -> KeyReference:
        key = KeyReference(str(uuid4()), role, KeyLifecycleState.ACTIVE, holder_id, replaces_key_id)
        self._keys[key.id] = key
        return key

    def _transition_device(
        self,
        device_id: str,
        *,
        allowed_from: tuple[DeviceTrustState, ...],
        target: DeviceTrustState,
        kind: SecurityEvidenceKind,
        reason: str,
    ) -> TrustedDevice:
        self._require_configured()
        if not reason.strip():
            raise ValueError("A device trust transition requires a reason.")
        previous = self._devices.get(device_id)
        if previous is None or previous.state not in allowed_from:
            raise ValueError("The device cannot make this trust-state transition.")
        updated = TrustedDevice(previous.id, previous.key_reference_id, target, previous.registered_at)
        self._devices[device_id] = updated
        self._append_evidence(kind, device_id, reason)
        return updated

    def _append_evidence(self, kind: SecurityEvidenceKind, subject_id: str, reason: str) -> None:
        if not reason.strip():
            raise ValueError("Security evidence requires a reason.")
        previous_id = self._evidence[-1].id if self._evidence else None
        self._evidence.append(SecurityEvidence(kind, subject_id, reason, previous_id))

    def _require_configured(self) -> None:
        if not self.is_configured:
            raise RuntimeError("Security Foundation has not been initialized.")


def _validate_time(moment: datetime, label: str) -> None:
    if moment.tzinfo is None:
        raise ValueError(f"{label} must be timezone-aware.")
