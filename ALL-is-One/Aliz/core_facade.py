"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from dataclasses import replace
from types import MappingProxyType
from Core.Identity.identity import AuthenticationContext
from Aliz import AlizDomainSnapshot


class AlizCoreFacade:
    @property
    def aliz_domain_snapshot(self) -> AlizDomainSnapshot:
        """Expose display-safe Alíz lifecycle facts, never domain service handles."""
        with self._lock:
            snapshot = self._aliz_domains.snapshot
            return replace(snapshot, preparation=MappingProxyType({
                **snapshot.preparation, "guard_dog": {
                    **self._guard_dog.diagnostic(),
                    "incident_storage_ready": self._guard_incident_store() is not None,
                    "incident_saved": self._guard_incident_saved,
                    "incident_storage_error": self._guard_incident_storage_error}}))

    def aliz_workspace(self, authentication: AuthenticationContext, *, project_id: str | None = None):
        """A private staging workspace, bound to an authenticated owner.

        The returned facade rechecks Core lifecycle, owner and device trust on
        every call. It cannot issue tokens, run integrations or canonicalize
        knowledge. Project selection never selects another owner.
        """
        from Knowledge.framework import AccessScope
        with self._lock:
            self._require_aliz_workspace_access(authentication)
            scope = AccessScope(self._identities.owner.id, project_id)
            return self._aliz_domains.workspace(scope=scope,
                require_authorized=lambda: self._require_aliz_workspace_access(authentication),
                lock=self._lock)

    def open_aliz_communication(self, authentication: AuthenticationContext, *,
                                project_id: str | None = None, duration_seconds: int = 1800):
        """Open an explicit local conversation; no capture, API call or memory write."""
        with self._lock:
            self._require_language_interpretation_access()
            workspace = self.aliz_workspace(authentication, project_id=project_id)
            for old in tuple(self._aliz_communication_sessions.values()):
                old.expire_if_due()
            if len(self._aliz_communication_sessions) >= 8:
                raise ValueError("Communication session limit reached; close a session first.")
            def require_authorized():
                self._require_language_interpretation_access()
                self._require_aliz_workspace_access(authentication)
            session = self._aliz_domains.communication(
                workspace=workspace, require_authorized=require_authorized, lock=self._lock,
                prepare_interpretation=self.prepare_language_interpretation,
                consume_interpretation=self.consume_language_interpretation,
                on_close=self._close_aliz_communication,
                duration_seconds=duration_seconds)
            self._aliz_communication_sessions[session.session_id] = session
            return session

    def _close_aliz_communication(self, session_id: str) -> None:
        self._aliz_communication_sessions.pop(session_id, None)
        self._user_interactions.clear_conversation(session_id)

    def checkpoint_aliz_framework(self, domain: str, key: str,
                                  authentication: AuthenticationContext, *, project_id: str | None = None) -> str:
        """Explicitly save a private, non-canonical framework checkpoint."""
        from Core.framework_state_storage import EncryptedFrameworkStatePort
        from Knowledge.framework import AccessScope
        with self._lock:
            workspace = self.aliz_workspace(authentication, project_id=project_id)
            if self._storage is None:
                raise RuntimeError("No encrypted storage is configured.")
            state = workspace.export_state(domain)
            port = EncryptedFrameworkStatePort(self._storage,
                scope=AccessScope(self._identities.owner.id, project_id),
                require_authorized=lambda: self._require_aliz_workspace_access(authentication))
            port.save(key, state)
            return state["sha256"]

    def restore_aliz_framework(self, domain: str, key: str, authentication: AuthenticationContext,
                               *, expected_checksum: str, project_id: str | None = None) -> None:
        """Restore only a checksum-bound checkpoint into the selected private scope."""
        from Core.framework_state_storage import EncryptedFrameworkStatePort
        from Knowledge.framework import AccessScope
        with self._lock:
            workspace = self.aliz_workspace(authentication, project_id=project_id)
            if self._storage is None:
                raise RuntimeError("No encrypted storage is configured.")
            port = EncryptedFrameworkStatePort(self._storage,
                scope=AccessScope(self._identities.owner.id, project_id),
                require_authorized=lambda: self._require_aliz_workspace_access(authentication))
            workspace.restore_state(domain, port.load(key), expected_checksum=expected_checksum)
