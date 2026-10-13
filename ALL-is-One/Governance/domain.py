"""Lifecycle facade for explicit guard verification and resource eligibility metadata."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Governance.constitution import ConstitutionGuard, ConstitutionGuardSnapshot, ConstitutionTrustBinding
from Governance.resources import LicenseGrant, ResourceKey, ResourceRecord, ResourceRegistry, ResourceReview, ResourceSpec, ResourceState, ResourceUse


class GovernanceDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


@dataclass(frozen=True, slots=True)
class GovernanceDomainSnapshot:
    state: GovernanceDomainState
    constitution: ConstitutionGuardSnapshot
    resource_count: int
    active_metadata_count: int
    revoked_resource_count: int

    @property
    def restricted(self) -> bool:
        return self.state is not GovernanceDomainState.READY or self.constitution.restricted

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({"state": self.state.value, "restricted": self.restricted,
            "constitution": self.constitution.diagnostic(), "resource_count": self.resource_count,
            "active_metadata_count": self.active_metadata_count, "revoked_resource_count": self.revoked_resource_count,
            "execution_enabled": False, "installation_enabled": False, "training_enabled": False,
            "persists_resources": False, "grants_authority": False})


class GovernanceDomain:
    def __init__(self) -> None:
        self._lock = RLock()
        self._state = GovernanceDomainState.CREATED
        self._guard = ConstitutionGuard()
        self._binding: ConstitutionTrustBinding | None = None
        self._resources = ResourceRegistry()

    def configure(self, *, binding: ConstitutionTrustBinding) -> GovernanceDomainSnapshot:
        with self._lock:
            self._guard.bind(binding)
            self._binding = binding
            return self.snapshot

    def start(self) -> GovernanceDomainSnapshot:
        with self._lock:
            if self._state is not GovernanceDomainState.READY:
                self._guard.invalidate("startup_verification_required")
                self._state = GovernanceDomainState.READY
            return self.snapshot

    def stop(self) -> GovernanceDomainSnapshot:
        with self._lock:
            self._state = GovernanceDomainState.STOPPED
            self._guard.invalidate("stopped_reverification_required")
            return self.snapshot

    def verify_constitution(self, content: bytes, *, version: str, owner_id: str) -> ConstitutionGuardSnapshot:
        with self._lock:
            self._require_ready()
            return self._guard.verify(content, version=version, owner_id=owner_id)

    def recover_constitution(self, content: bytes, *, version: str, owner_id: str,
                            recovery_reference: str) -> ConstitutionGuardSnapshot:
        with self._lock:
            self._require_ready()
            return self._guard.recover(content, version=version, owner_id=owner_id,
                                       recovery_reference=recovery_reference)

    def mark_constitution_unavailable(self, reason: str) -> ConstitutionGuardSnapshot:
        with self._lock:
            self._require_ready()
            return self._guard.mark_unavailable(reason)

    def discover_resource(self, spec: ResourceSpec) -> ResourceRecord:
        with self._lock:
            self._require_ready()
            return self._resources.discover(spec)

    def stage_resource(self, key: ResourceKey, *, content: bytes) -> ResourceRecord:
        with self._lock:
            self._require_ready()
            return self._resources.stage(key, content=content)

    def register_license(self, grant: LicenseGrant) -> None:
        with self._lock:
            self._require_verified()
            self._require_owner_review(grant.reviewer_id)
            self._resources.register_license(grant)

    def validate_resource(self, key: ResourceKey, *, review: ResourceReview) -> ResourceRecord:
        with self._lock:
            self._require_verified()
            self._require_owner_review(review.reviewer_id)
            return self._resources.validate(key, review=review)

    def activate_resource(self, key: ResourceKey) -> ResourceRecord:
        with self._lock:
            self._require_verified()
            return self._resources.activate(key)

    def revoke_resource(self, key: ResourceKey, *, reason: str) -> tuple[ResourceRecord, ...]:
        with self._lock:
            self._require_ready()
            return self._resources.revoke(key, reason=reason)

    def revoke_license(self, key: ResourceKey, *, reason: str) -> tuple[ResourceRecord, ...]:
        with self._lock:
            self._require_ready()
            return self._resources.revoke_license(key, reason=reason)

    def can_use_resource(self, key: ResourceKey, use: ResourceUse) -> bool:
        """Metadata eligibility only; caller still needs Core policy and action approval."""
        with self._lock:
            if self.snapshot.restricted:
                return False
            return self._resources.can_use(key, use)

    @property
    def resource_snapshot(self) -> tuple[ResourceRecord, ...]:
        with self._lock:
            return self._resources.snapshot

    @property
    def snapshot(self) -> GovernanceDomainSnapshot:
        with self._lock:
            resources = self._resources.snapshot
            return GovernanceDomainSnapshot(self._state, self._guard.snapshot, len(resources),
                sum(record.state is ResourceState.ACTIVE for record in resources),
                sum(record.state is ResourceState.REVOKED for record in resources))

    def _require_ready(self) -> None:
        if self._state is not GovernanceDomainState.READY:
            raise RuntimeError("Governance metadata operations require READY state.")

    def _require_verified(self) -> None:
        self._require_ready()
        if self._guard.snapshot.restricted:
            raise RuntimeError("Resource eligibility changes require an explicitly verified Constitution binding.")

    def _require_owner_review(self, reviewer_id: str) -> None:
        # This cross-check is not native authentication or an action authorization.
        if self._binding is None or reviewer_id != self._binding.owner_id:
            raise ValueError("This facade requires a review attributed to the bound owner; Core authenticates it.")
