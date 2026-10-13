"""Explicit Constitution byte verification against an externally reviewed trust anchor.

A hash match proves byte equality only. Core must supply the authenticated review
and invoke verification when it needs fresh evidence. No file watcher, trusted
signature, authentication, file repair, or automatic trust-on-first-use is claimed.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from hashlib import sha256
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Identity.contracts import _digest, _text


@dataclass(frozen=True, slots=True)
class ConstitutionTrustBinding:
    binding_id: str
    constitution_id: str
    version: str
    sha256_digest: str
    owner_id: str
    authority_reference: str
    review_reference: str

    def __post_init__(self) -> None:
        for value in (self.binding_id, self.constitution_id, self.version, self.owner_id,
                      self.authority_reference, self.review_reference):
            _text(value, "Reviewed Constitution binding reference")
        _digest(self.sha256_digest)


class ConstitutionGuardStatus(StrEnum):
    UNBOUND = "unbound"
    PENDING = "pending_verification"
    VERIFIED = "verified_bytes_against_binding"
    RESTRICTED = "restricted"


@dataclass(frozen=True, slots=True)
class ConstitutionGuardSnapshot:
    status: ConstitutionGuardStatus
    binding_id: str | None
    observed_digest: str | None
    checked_at: datetime | None
    reason: str
    recovery_required: bool
    verification_count: int
    recovery_reference: str | None

    @property
    def restricted(self) -> bool:
        return self.status is not ConstitutionGuardStatus.VERIFIED

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({"status": self.status.value, "binding_id": self.binding_id,
            "observed_digest": self.observed_digest,
            "checked_at": self.checked_at.isoformat() if self.checked_at else None,
            "reason": self.reason, "restricted": self.restricted,
            "recovery_required": self.recovery_required, "verification_count": self.verification_count,
            "recovery_reference": self.recovery_reference, "verification_mode": "explicit_supplied_bytes",
            "continuous_monitoring": False, "signature_verified": False,
            "authenticates_owner": False, "grants_authority": False})


class ConstitutionGuard:
    def __init__(self) -> None:
        self._lock = RLock()
        self._binding: ConstitutionTrustBinding | None = None
        self._status = ConstitutionGuardStatus.UNBOUND
        self._observed_digest: str | None = None
        self._checked_at: datetime | None = None
        self._reason = "no_reviewed_binding"
        self._recovery_required = False
        self._count = 0
        self._recovery_reference: str | None = None

    def bind(self, binding: ConstitutionTrustBinding) -> ConstitutionGuardSnapshot:
        with self._lock:
            if type(binding) is not ConstitutionTrustBinding:
                raise TypeError("An explicit reviewed trust binding is required.")
            if self._binding is not None and self._binding != binding:
                raise ValueError("Changing a trust root requires a separate reviewed governance workflow.")
            self._binding = binding
            # Rebinding must not clear a latched integrity failure.
            if not self._recovery_required:
                self._status = ConstitutionGuardStatus.PENDING
                self._reason = "binding_supplied_verification_required"
            return self.snapshot

    def invalidate(self, reason: str) -> ConstitutionGuardSnapshot:
        with self._lock:
            _text(reason, "Invalidation reason")
            self._status = (ConstitutionGuardStatus.RESTRICTED if self._recovery_required else
                            ConstitutionGuardStatus.PENDING if self._binding else ConstitutionGuardStatus.UNBOUND)
            self._reason = reason
            self._checked_at = None
            self._observed_digest = None
            return self.snapshot

    def mark_unavailable(self, reason: str) -> ConstitutionGuardSnapshot:
        with self._lock:
            _text(reason, "Unavailable reason")
            self._status = ConstitutionGuardStatus.RESTRICTED
            self._reason = reason
            self._recovery_required = True
            self._checked_at = datetime.now(timezone.utc)
            self._observed_digest = None
            self._recovery_reference = None
            return self.snapshot

    def verify(self, content: bytes, *, version: str, owner_id: str) -> ConstitutionGuardSnapshot:
        with self._lock:
            if not self._check(content, version, owner_id):
                return self.snapshot
            if self._recovery_required:
                self._status = ConstitutionGuardStatus.RESTRICTED
                self._reason = "matching_bytes_but_explicit_recovery_required"
            else:
                self._status = ConstitutionGuardStatus.VERIFIED
                self._reason = "supplied_bytes_match_reviewed_binding"
            return self.snapshot

    def recover(self, content: bytes, *, version: str, owner_id: str,
                recovery_reference: str) -> ConstitutionGuardSnapshot:
        """Verify caller-restored known-good bytes. This method never repairs files."""
        with self._lock:
            _text(recovery_reference, "Explicit recovery review reference")
            if not self._recovery_required:
                raise ValueError("Recovery requires a prior integrity failure.")
            if self._check(content, version, owner_id):
                self._recovery_required = False
                self._recovery_reference = recovery_reference
                self._status = ConstitutionGuardStatus.VERIFIED
                self._reason = "known_good_bytes_reverified_after_explicit_recovery"
            return self.snapshot

    def _check(self, content: bytes, version: str, owner_id: str) -> bool:
        self._count += 1
        self._checked_at = datetime.now(timezone.utc)
        self._recovery_reference = None
        if not isinstance(content, bytes):
            self.mark_unavailable("invalid_constitution_bytes")
            raise TypeError("Constitution verification accepts bytes only.")
        self._observed_digest = sha256(content).hexdigest()
        if self._binding is None:
            self._status = ConstitutionGuardStatus.UNBOUND
            self._reason = "bytes_cannot_establish_their_own_trust_anchor"
            return False
        if (self._binding.sha256_digest != self._observed_digest or
            self._binding.version != version or self._binding.owner_id != owner_id):
            self._status = ConstitutionGuardStatus.RESTRICTED
            self._reason = "constitution_digest_version_or_owner_mismatch"
            self._recovery_required = True
            return False
        return True

    @property
    def snapshot(self) -> ConstitutionGuardSnapshot:
        with self._lock:
            return ConstitutionGuardSnapshot(self._status, self._binding.binding_id if self._binding else None,
                self._observed_digest, self._checked_at, self._reason, self._recovery_required,
                self._count, self._recovery_reference)
