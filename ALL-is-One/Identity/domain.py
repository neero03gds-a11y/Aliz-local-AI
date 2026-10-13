"""Core-configured in-memory identity facade with no persistence or authentication."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Identity.contracts import CoreIdentity, _text


class IdentityDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class IdentityDomainSnapshot:
    state: IdentityDomainState
    configured: bool
    binding_current: bool
    revision: int | None
    content_digest: str | None
    continuity_digest: str | None
    reason: str

    @property
    def restricted(self) -> bool:
        return self.state is not IdentityDomainState.READY or not self.binding_current

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({"state": self.state.value, "configured": self.configured,
            "binding_current": self.binding_current, "restricted": self.restricted,
            "revision": self.revision, "content_digest": self.content_digest,
            "continuity_digest": self.continuity_digest, "reason": self.reason,
            "grants_authority": False, "persists_identity": False})


class IdentityDomain:
    def __init__(self) -> None:
        self._lock = RLock()
        self._state = IdentityDomainState.CREATED
        self._identity: CoreIdentity | None = None
        self._binding_current = False
        self._reason = "unbound"
        self._authority_reference: str | None = None
        self._review_references: tuple[str, ...] = ()

    def configure(self, identity: CoreIdentity, *, owner_id: str, constitution_version: str,
                  constitution_digest: str, authority_reference: str) -> IdentityDomainSnapshot:
        """Cross-check data against caller-selected Core references, not authenticate them."""
        with self._lock:
            self._binding_current = False
            self._reason = "binding_verification_required"
            if type(identity) is not CoreIdentity:
                raise TypeError("An immutable CoreIdentity is required.")
            _text(authority_reference, "Core authority reference")
            if (identity.owner_relationship.owner_id != owner_id or
                identity.fundamental.constitution_version != constitution_version or
                identity.fundamental.constitution_digest != constitution_digest):
                self._reason = "core_reference_mismatch"
                raise ValueError("Identity does not match the selected Core owner/Constitution references.")
            if self._identity is not None and self._identity != identity:
                self._reason = "explicit_revision_required"
                raise ValueError("Configured identity changes require an explicit reviewed revision.")
            self._identity = identity
            self._authority_reference = authority_reference
            self._binding_current = True
            self._reason = "core_references_matched_not_authenticated"
            return self.snapshot

    def revise(self, identity: CoreIdentity, *, review_reference: str) -> CoreIdentity:
        with self._lock:
            self._require_bound()
            _text(review_reference, "Identity revision review")
            if type(identity) is not CoreIdentity:
                raise TypeError("An immutable CoreIdentity is required.")
            if review_reference in self._review_references:
                raise ValueError("An identity review reference cannot be reused for another revision.")
            identity.assert_successor(self._identity)
            self._identity = identity
            self._review_references += (review_reference,)
            return identity

    def revoke_binding(self, reason: str) -> IdentityDomainSnapshot:
        with self._lock:
            _text(reason, "Revocation reason")
            self._binding_current = False
            self._reason = reason
            return self.snapshot

    def start(self) -> IdentityDomainSnapshot:
        with self._lock:
            self._state = IdentityDomainState.READY
            return self.snapshot

    def stop(self) -> IdentityDomainSnapshot:
        with self._lock:
            self._state = IdentityDomainState.STOPPED
            self._binding_current = False
            self._reason = "stopped_rebind_required"
            return self.snapshot

    @property
    def identity(self) -> CoreIdentity | None:
        with self._lock:
            return self._identity

    @property
    def snapshot(self) -> IdentityDomainSnapshot:
        with self._lock:
            value = self._identity
            return IdentityDomainSnapshot(self._state, value is not None, self._binding_current,
                value.revision if value else None, value.content_digest if value else None,
                value.continuity_digest if value else None, self._reason)

    def _require_bound(self) -> None:
        if self._state is not IdentityDomainState.READY or not self._binding_current:
            raise RuntimeError("Identity revisions require a running, explicitly bound domain.")
