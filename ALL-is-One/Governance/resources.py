"""In-memory resource, dependency and reviewed-license lifecycle.

ACTIVE means metadata is eligible for a stated use, never that code was loaded,
a model trained, data installed, a signature verified, or Core granted an action.
The caller supplies review/evidence references; these references are not credentials.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from enum import StrEnum
from hashlib import sha256
from threading import RLock
from types import MappingProxyType
from typing import Mapping

from Identity.contracts import _digest, _strings, _text


class ResourceState(StrEnum):
    DISCOVERED = "discovered"
    STAGED = "staged"
    VALIDATED = "validated"
    ACTIVE = "active"
    REVOKED = "revoked"


class ResourceKind(StrEnum):
    CODE = "code"
    MODEL = "model"
    DATA = "data"
    KNOWLEDGE = "knowledge"
    LICENSE = "license"


class ResourceUse(StrEnum):
    READ = "read"
    DOCUMENTATION = "documentation"
    KNOWLEDGE_INGESTION = "knowledge_ingestion"
    INFERENCE = "inference"
    TRAINING = "training"
    MODIFICATION = "modification"
    DISTRIBUTION = "distribution"
    RUNTIME_EXECUTION = "runtime_execution"


def _uses(values: tuple[ResourceUse, ...]) -> None:
    if (not isinstance(values, tuple) or not values or
        any(type(value) is not ResourceUse for value in values) or len(set(values)) != len(values)):
        raise ValueError("Allowed uses must be a nonempty immutable set of ResourceUse values.")


@dataclass(frozen=True, slots=True, order=True)
class ResourceKey:
    resource_id: str
    version: str

    def __post_init__(self) -> None:
        _text(self.resource_id, "Resource id")
        _text(self.version, "Resource version")


@dataclass(frozen=True, slots=True)
class ResourceDependency:
    key: ResourceKey
    sha256_digest: str

    def __post_init__(self) -> None:
        if type(self.key) is not ResourceKey:
            raise TypeError("Dependency requires an exact ResourceKey.")
        _digest(self.sha256_digest)


@dataclass(frozen=True, slots=True)
class ResourceSpec:
    key: ResourceKey
    kind: ResourceKind
    source_reference: str
    sha256_digest: str
    allowed_uses: tuple[ResourceUse, ...]
    license_reference: ResourceDependency | None = None
    dependencies: tuple[ResourceDependency, ...] = ()

    def __post_init__(self) -> None:
        if type(self.key) is not ResourceKey or type(self.kind) is not ResourceKind:
            raise TypeError("Typed resource identity and kind are required.")
        _text(self.source_reference, "Resource source reference")
        _digest(self.sha256_digest)
        _uses(self.allowed_uses)
        if (not isinstance(self.dependencies, tuple) or
            any(type(dep) is not ResourceDependency for dep in self.dependencies)):
            raise TypeError("Dependencies must be immutable exact resource references.")
        if self.kind is ResourceKind.LICENSE:
            if self.license_reference is not None:
                raise ValueError("License artifacts are reviewed directly, not self-licensed.")
            if not set(self.allowed_uses) <= {ResourceUse.READ, ResourceUse.DOCUMENTATION}:
                raise ValueError("License metadata cannot be executable, trainable or model content.")
        elif type(self.license_reference) is not ResourceDependency:
            raise ValueError("A resource requires an exact license artifact reference.")
        all_dependencies = self.all_dependencies
        keys = [dep.key for dep in all_dependencies]
        if len(set(keys)) != len(keys) or self.key in keys:
            raise ValueError("Dependencies must be unique and cannot reference themselves.")

    @property
    def all_dependencies(self) -> tuple[ResourceDependency, ...]:
        return self.dependencies + ((self.license_reference,) if self.license_reference else ())

    @property
    def reference(self) -> ResourceDependency:
        return ResourceDependency(self.key, self.sha256_digest)


@dataclass(frozen=True, slots=True)
class ResourceReview:
    resource: ResourceDependency
    permitted_uses: tuple[ResourceUse, ...]
    reviewer_id: str
    review_reference: str
    evidence_references: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.resource) is not ResourceDependency:
            raise TypeError("Review requires an exact resource reference.")
        _uses(self.permitted_uses)
        _text(self.reviewer_id, "Resource reviewer")
        _text(self.review_reference, "Resource review reference")
        _strings(self.evidence_references, "Resource review evidence")
        if not self.evidence_references:
            raise ValueError("Resource review requires evidence references.")


@dataclass(frozen=True, slots=True)
class LicenseGrant:
    resource: ResourceDependency
    license: ResourceDependency
    allowed_uses: tuple[ResourceUse, ...]
    reviewer_id: str
    review_reference: str
    evidence_references: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.resource) is not ResourceDependency or type(self.license) is not ResourceDependency:
            raise TypeError("License grants must bind exact artifact and license versions/digests.")
        _uses(self.allowed_uses)
        _text(self.reviewer_id, "License reviewer")
        _text(self.review_reference, "License review reference")
        _strings(self.evidence_references, "License evidence")
        if not self.evidence_references:
            raise ValueError("License use decisions require explicit evidence.")


@dataclass(frozen=True, slots=True)
class ResourceRecord:
    spec: ResourceSpec
    state: ResourceState
    revision: int
    observed_digest: str | None = None
    review: ResourceReview | None = None
    reason: str = "discovered_metadata_only"

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({"resource_id": self.spec.key.resource_id, "version": self.spec.key.version,
            "kind": self.spec.kind.value, "state": self.state.value, "revision": self.revision,
            "source_reference": self.spec.source_reference, "sha256_digest": self.spec.sha256_digest,
            "observed_digest": self.observed_digest, "reason": self.reason,
            "permitted_uses": tuple(use.value for use in self.review.permitted_uses) if self.review else (),
            "review_reference": self.review.review_reference if self.review else None,
            "dependency_count": len(self.spec.all_dependencies), "installed": False,
            "imported": False, "signature_verified": False, "grants_authority": False})


class DependencyRegistry:
    """An acyclic graph of exact version keys; no import resolver or installer."""
    def __init__(self) -> None:
        self._lock = RLock()
        self._edges: dict[ResourceKey, tuple[ResourceKey, ...]] = {}

    def register(self, key: ResourceKey, dependencies: tuple[ResourceKey, ...]) -> None:
        with self._lock:
            if type(key) is not ResourceKey or not isinstance(dependencies, tuple):
                raise TypeError("Dependency graph requires immutable resource keys.")
            if any(type(dep) is not ResourceKey for dep in dependencies):
                raise TypeError("Dependency references must be resource keys.")
            if key in self._edges:
                raise ValueError("A versioned dependency entry cannot be replaced.")
            if key in dependencies or len(set(dependencies)) != len(dependencies):
                raise ValueError("Duplicate or self dependency.")
            candidate = {**self._edges, key: dependencies}
            visiting: set[ResourceKey] = set()
            complete: set[ResourceKey] = set()
            def visit(node):
                if node in visiting:
                    raise ValueError("Resource dependencies cannot contain a cycle.")
                if node in complete:
                    return
                visiting.add(node)
                for dependency in candidate.get(node, ()):
                    visit(dependency)
                visiting.remove(node)
                complete.add(node)
            for node in candidate:
                visit(node)
            self._edges = candidate

    def dependents(self, key: ResourceKey) -> tuple[ResourceKey, ...]:
        with self._lock:
            affected = {key}
            while True:
                added = {candidate for candidate, deps in self._edges.items() if any(dep in affected for dep in deps)} - affected
                if not added:
                    return tuple(sorted(affected - {key}))
                affected |= added


class LicenseRegistry:
    """Version/digest-bound reviewed use grants, without asserting legal correctness."""
    def __init__(self) -> None:
        self._lock = RLock()
        self._grants: dict[ResourceKey, LicenseGrant] = {}
        self._revoked: set[ResourceKey] = set()

    def register(self, grant: LicenseGrant) -> None:
        with self._lock:
            if type(grant) is not LicenseGrant:
                raise TypeError("LicenseGrant is required.")
            if grant.resource.key in self._grants:
                raise ValueError("Existing license use decisions cannot be silently expanded.")
            self._grants[grant.resource.key] = grant

    def get(self, key: ResourceKey) -> LicenseGrant | None:
        with self._lock:
            return None if key in self._revoked else self._grants.get(key)

    def revoke(self, key: ResourceKey) -> None:
        with self._lock:
            if key not in self._grants:
                raise KeyError(key)
            self._revoked.add(key)


class ResourceRegistry:
    """Atomic metadata lifecycle; a reviewed resource remains subject to Core policy."""
    def __init__(self) -> None:
        self._lock = RLock()
        self._records: dict[ResourceKey, ResourceRecord] = {}
        self._dependencies = DependencyRegistry()
        self._licenses = LicenseRegistry()

    def discover(self, spec: ResourceSpec) -> ResourceRecord:
        with self._lock:
            if type(spec) is not ResourceSpec:
                raise TypeError("ResourceSpec is required.")
            if spec.key in self._records:
                raise ValueError("This exact resource id/version is already registered.")
            self._dependencies.register(spec.key, tuple(dep.key for dep in spec.all_dependencies))
            record = ResourceRecord(spec, ResourceState.DISCOVERED, 1)
            self._records[spec.key] = record
            return record

    def stage(self, key: ResourceKey, *, content: bytes) -> ResourceRecord:
        with self._lock:
            record = self._in_state(key, ResourceState.DISCOVERED)
            if not isinstance(content, bytes):
                raise TypeError("Staging verifies supplied bytes without retaining them.")
            digest = sha256(content).hexdigest()
            if digest != record.spec.sha256_digest:
                self.revoke(key, reason="staged_digest_mismatch")
                raise ValueError("Staged bytes do not match the resource manifest.")
            return self._replace(record, ResourceState.STAGED, observed_digest=digest, reason="supplied_bytes_match_manifest")

    def register_license(self, grant: LicenseGrant) -> None:
        with self._lock:
            if type(grant) is not LicenseGrant:
                raise TypeError("LicenseGrant is required.")
            resource = self.get(grant.resource.key)
            license_record = self._matching_dependency(grant.license)
            if resource.state is ResourceState.REVOKED or license_record.state is ResourceState.REVOKED:
                raise ValueError("Revoked resources cannot gain new license grants.")
            if (resource.spec.reference != grant.resource or resource.spec.license_reference != grant.license or
                license_record.spec.kind is not ResourceKind.LICENSE):
                raise ValueError("License grant must bind the exact declared license and resource.")
            if not set(grant.allowed_uses) <= set(resource.spec.allowed_uses):
                raise ValueError("A license grant cannot expand the declared resource scope.")
            self._licenses.register(grant)

    def validate(self, key: ResourceKey, *, review: ResourceReview) -> ResourceRecord:
        with self._lock:
            record = self._in_state(key, ResourceState.STAGED)
            if type(review) is not ResourceReview or review.resource != record.spec.reference:
                raise ValueError("Review must match the staged resource version and digest.")
            if not set(review.permitted_uses) <= set(record.spec.allowed_uses):
                raise ValueError("Review cannot expand declared use scope.")
            self._check_license(record, review.permitted_uses)
            return self._replace(record, ResourceState.VALIDATED, review=review, reason="external_review_evidence_recorded")

    def activate(self, key: ResourceKey) -> ResourceRecord:
        with self._lock:
            record = self._in_state(key, ResourceState.VALIDATED)
            self._check_dependencies(record)
            self._check_license(record, record.review.permitted_uses)
            return self._replace(record, ResourceState.ACTIVE, reason="metadata_eligible_no_execution_or_install")

    def revoke(self, key: ResourceKey, *, reason: str) -> tuple[ResourceRecord, ...]:
        with self._lock:
            _text(reason, "Revocation reason")
            self.get(key)
            changed = []
            for affected in (key,) + self._dependencies.dependents(key):
                record = self._records.get(affected)
                if record is not None and record.state is not ResourceState.REVOKED:
                    cause = reason if affected == key else f"dependency_revoked:{key.resource_id}@{key.version}"
                    changed.append(self._replace(record, ResourceState.REVOKED, reason=cause))
            return tuple(changed)

    def revoke_license(self, key: ResourceKey, *, reason: str) -> tuple[ResourceRecord, ...]:
        with self._lock:
            _text(reason, "License revocation reason")
            self._licenses.revoke(key)
            return self.revoke(key, reason=reason)

    def can_use(self, key: ResourceKey, use: ResourceUse) -> bool:
        with self._lock:
            if type(use) is not ResourceUse:
                raise TypeError("An explicit ResourceUse scope is required.")
            record = self._records.get(key)
            if record is None or record.state is not ResourceState.ACTIVE or use not in record.review.permitted_uses:
                return False
            try:
                self._check_dependencies(record)
                self._check_license(record, (use,))
            except (KeyError, ValueError):
                return False
            return True

    def get(self, key: ResourceKey) -> ResourceRecord:
        with self._lock:
            return self._records[key]

    @property
    def snapshot(self) -> tuple[ResourceRecord, ...]:
        with self._lock:
            return tuple(self._records[key] for key in sorted(self._records))

    def _in_state(self, key, state):
        record = self.get(key)
        if record.state is not state:
            raise ValueError(f"Resource must be {state.value}, not {record.state.value}.")
        return record

    def _replace(self, record, state, **changes):
        updated = replace(record, state=state, revision=record.revision + 1, **changes)
        self._records[record.spec.key] = updated
        return updated

    def _matching_dependency(self, dependency):
        record = self.get(dependency.key)
        if record.spec.sha256_digest != dependency.sha256_digest:
            raise ValueError("Dependency hash does not match its exact version.")
        return record

    def _check_dependencies(self, record):
        for dependency in record.spec.all_dependencies:
            if self._matching_dependency(dependency).state is not ResourceState.ACTIVE:
                raise ValueError("Every exact dependency must be active before resource eligibility.")

    def _check_license(self, record, uses):
        if record.spec.kind is ResourceKind.LICENSE:
            return
        license_record = self._matching_dependency(record.spec.license_reference)
        grant = self._licenses.get(record.spec.key)
        if (license_record.spec.kind is not ResourceKind.LICENSE or
            license_record.state is not ResourceState.ACTIVE or grant is None or
            grant.resource != record.spec.reference or grant.license != record.spec.license_reference or
            not set(uses) <= set(grant.allowed_uses)):
            raise ValueError("An active exact license artifact and reviewed use grant are required.")
