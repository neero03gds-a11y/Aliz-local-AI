"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from Core.Identity.Constitution.IdentityConstitution import ConstitutionReference
from Core.Identity.identity import AssuranceLevel, AuthenticationContext, AuthorizationEvaluator, AuthorizationRequirement, AuthorizationStatus
from Core.Identity.security import SecurityStatus
from Core.session_safety import SessionSafetyState
from Core.storage import StorageStatus
from Identity.contracts import CoreIdentity
from Governance.constitution import ConstitutionTrustBinding
from Core.lifecycle_state import CoreState


class AlizAuthorityKernel:
    def install_aliz_identity(self, identity: CoreIdentity, binding: ConstitutionTrustBinding,
                              authentication: AuthenticationContext) -> None:
        """Install explicitly reviewed identity data, never infer it from a provider."""
        from Core.aliz_identity_storage import AlizIdentityStorage
        with self._lock:
            self._require_aliz_workspace_access(authentication)
            if self._storage is None or self._storage.info.status is not StorageStatus.READY:
                raise RuntimeError("Identity installation requires ready encrypted storage.")
            if self._aliz_identity_configuration is not None or self._aliz_constitution_binding is not None:
                raise ValueError("Identity is already configured; use a reviewed migration.")
            constitution = self.runtime.constitution
            current = ConstitutionReference.load(self._constitution_path)
            if current != constitution or binding.sha256_digest != constitution.content_digest or binding.version != constitution.version:
                raise ValueError("The reviewed binding must match the current adopted Constitution.")
            port = AlizIdentityStorage(self._storage, self._identities.owner.id)
            port.install(identity, binding, require_authorized=lambda: self._require_aliz_workspace_access(authentication))
            self._aliz_domains.configure_identity(identity, binding, content=self._constitution_path.read_bytes(),
                version=constitution.version, digest=constitution.content_digest, owner_id=self._identities.owner.id)
            self._aliz_identity_configuration = identity
            self._aliz_constitution_binding = binding
            self._start_aliz_guard_dog()

    def _require_aliz_workspace_access(self, authentication: AuthenticationContext) -> None:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Alíz workspace requires READY Core state.")
            if not isinstance(authentication, AuthenticationContext):
                raise PermissionError("Alíz workspace requires authenticated owner context.")
            authorization = AuthorizationEvaluator().evaluate(self._identities, authentication,
                AuthorizationRequirement(minimum_assurance=AssuranceLevel.HIGH, owner_only=True), significant=True)
            if authorization.status is not AuthorizationStatus.PERMITTED:
                raise PermissionError("Alíz workspace requires high-assurance owner access.")
            if self._security.evaluate_sensitive_device(authentication.device_id).status is not SecurityStatus.PERMITTED:
                raise PermissionError("Alíz workspace requires a trusted device.")
            self._check_aliz_constitution_binding()

    def _require_language_interpretation_access(self) -> None:
        if self._state is not CoreState.READY:
            raise RuntimeError("Core can interpret language only in READY state.")
        if self._session_safety.snapshot.state is SessionSafetyState.RESTRICTED:
            raise RuntimeError("Language interpretation is blocked in a restricted session.")
        self._check_aliz_constitution_binding()

    def _check_aliz_constitution_binding(self) -> None:
        """Recheck an explicitly configured trust anchor at authority boundaries.

        Legacy installations retain their existing Core policy checks. No trust
        anchor is manufactured from whichever file happens to be on disk.
        """
        self._guard_dog.check()
        if self._aliz_constitution_binding is None:
            return
        try:
            content = self._constitution_path.read_bytes()
        except OSError:
            content = b""
        owner_id = self._identities.owner.id if self._identities.is_configured else "unconfigured"
        checked = self._aliz_domains.verify_constitution(
            content, version=self.runtime.constitution.version, owner_id=owner_id)
        if checked.restricted:
            self._guard_dog.restrict_constitution()
            raise RuntimeError("The configured Alíz Constitution guard is restricted; reviewed recovery is required.")

    def _start_aliz_guard_dog(self) -> None:
        binding = self._aliz_constitution_binding
        if binding is None:
            if self._guard_dog_pins:
                raise ValueError("Guard Dog pins require an explicit Constitution binding.")
            return
        pins = self._aliz_guard_dog_pin_configuration()
        store = self._guard_incident_store()
        saved = store.load() if store is not None else None
        if saved is not None and saved['restricted']:
            self._guard_incident_saved = True
            self._guard_dog.restore_incident(pins)
        self._guard_dog.start(pins)

    def _aliz_guard_dog_pin_configuration(self):
        binding = self._aliz_constitution_binding
        if binding is None:
            raise ValueError("No reviewed Constitution binding.")
        pins = dict(self._guard_dog_pins)
        constitution_path = str(self._constitution_path.absolute())
        if constitution_path in pins and pins[constitution_path] != binding.sha256_digest:
            raise ValueError("Constitution pin conflicts with the reviewed binding.")
        pins[constitution_path] = binding.sha256_digest
        return pins

    def _on_guard_dog_restricted(self, reason: str) -> None:
        """Core-owned fail-closed reaction; no AI repair or privilege escalation."""
        self._session_safety.restrict("aliz_guard_dog")
        self._approved_actions.clear()
        for conversation in tuple(self._aliz_communication_sessions.values()):
            conversation.close()
        self._aliz_domains.mark_constitution_unavailable("guard_dog_restricted")
        self._persist_guard_incident(reason)

    def _guard_incident_store(self):
        if (self._storage is None or self._storage.info.status is not StorageStatus.READY
                or not self._identities.is_configured or self._aliz_constitution_binding is None):
            return None
        from Core.guard_dog_state import GuardDogIncidentStorage
        return GuardDogIncidentStorage(self._storage, self._identities.owner.id,
                                       self._aliz_guard_dog_pin_configuration())

    def _persist_guard_incident(self, reason: str) -> None:
        if self._guard_incident_saved:
            return
        try:
            store = self._guard_incident_store()
            if store is not None:
                store.save(restricted=True, reason=reason)
                self._guard_incident_saved = True
                self._guard_incident_storage_error = False
        except Exception:
            # Preserve the in-memory restriction even if encrypted persistence fails.
            self._guard_incident_storage_error = True

    def recover_aliz_guard_dog(self, authentication: AuthenticationContext, *, review_reference: str):
        """Explicit owner recovery of the SAME pins, never automatic file repair."""
        with self._lock:
            if self._state not in (CoreState.READY, CoreState.STOPPED, CoreState.FAILED) or self._aliz_constitution_binding is None:
                raise RuntimeError("Recovery requires an initialized Core with a reviewed binding.")
            constitution_status = self._aliz_domains.snapshot.governance['constitution']
            if not (constitution_status['recovery_required'] or self._guard_dog.diagnostic()['recovery_required']):
                raise ValueError("Recovery requires a latched integrity incident.")
            if not isinstance(authentication, AuthenticationContext):
                raise PermissionError("Recovery requires authenticated owner context.")
            authorization = AuthorizationEvaluator().evaluate(self._identities, authentication,
                AuthorizationRequirement(minimum_assurance=AssuranceLevel.HIGH, owner_only=True), significant=True)
            if (authorization.status is not AuthorizationStatus.PERMITTED
                    or self._security.evaluate_sensitive_device(authentication.device_id).status is not SecurityStatus.PERMITTED):
                raise PermissionError("Recovery requires high-assurance owner and trusted device.")
            if not isinstance(review_reference, str) or not review_reference.strip() or len(review_reference) > 256:
                raise ValueError("An explicit bounded recovery review reference is required.")
            def verify_known_good():
                reference = ConstitutionReference.load(self._constitution_path)
                binding = self._aliz_constitution_binding
                if reference.version != binding.version or reference.content_digest != binding.sha256_digest:
                    raise ValueError("Recovery cannot change the adopted Constitution.")
                snapshot = self._aliz_domains.recover_constitution(
                    self._constitution_path.read_bytes(), version=reference.version,
                    owner_id=self._identities.owner.id, recovery_reference=review_reference)
                if snapshot.restricted:
                    raise RuntimeError("Known-good Constitution recovery was rejected.")
                store = self._guard_incident_store()
                if store is not None:
                    store.save(restricted=False, reason="owner_reviewed_recovery", review_reference=review_reference)
                elif self._guard_incident_saved or self._guard_incident_storage_error:
                    raise RuntimeError("Recovery requires the incident store to become available again.")
                self._guard_incident_saved = False
                self._guard_incident_storage_error = False
            was_ready = self._state is CoreState.READY
            self._guard_dog.recover(pins=self._aliz_guard_dog_pin_configuration(),
                verify_known_good=verify_known_good, resume_monitor=was_ready)
            if not was_ready:
                self._state = CoreState.STOPPED
            # Session remains restricted until the owner explicitly resumes it.
            return self._guard_dog.diagnostic()
