"""Lifecycle composition for passive, non-authoritative Alíz domains."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping, TYPE_CHECKING

from Capabilities.ExternalRuntime import DisabledExternalRuntime
from Capabilities.ExternalRuntime.planning import ExternalRuntimePlanningService
from Cognition import LocalCognitionDomain
if TYPE_CHECKING:
    from Core.cognition_evidence import CognitionStatement
    from Core.hybrid_cognition import HybridCognitionResult
    from Core.response_composition import ResponseLanguage
from Knowledge.domain import KnowledgeDomain
from Language import InputModality, LanguageDomain, LanguagePreparation, MeaningDiff, ResponsePlan
from Learning import LearningDomain
from Memory import MemoryDomain
from Neural import NeuralRuntime
from Identity.domain import IdentityDomain
from Identity.contracts import CoreIdentity
from Governance.domain import GovernanceDomain
from Governance.constitution import ConstitutionTrustBinding
from Aliz.resource_policy import KnowledgeResourcePolicy


class AlizDomainState(StrEnum):
    CREATED = "created"
    READY = "ready"
    STOPPED = "stopped"


def _display_value(value):
    if isinstance(value, Mapping):
        return {key: _display_value(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return tuple(_display_value(item) for item in value)
    return value


@dataclass(frozen=True, slots=True)
class AlizDomainSnapshot:
    state: AlizDomainState
    language: Mapping[str, object]
    cognition: Mapping[str, object]
    knowledge: Mapping[str, object]
    memory: Mapping[str, object]
    learning: Mapping[str, object]
    neural: Mapping[str, object]
    external_runtime: Mapping[str, object]
    identity: Mapping[str, object]
    governance: Mapping[str, object]
    preparation: Mapping[str, object]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "state": self.state.value,
                "language": dict(self.language),
                "cognition": dict(self.cognition),
                "knowledge": dict(self.knowledge),
                "memory": dict(self.memory),
                "learning": dict(self.learning),
                "neural": dict(self.neural),
                "external_runtime": dict(self.external_runtime),
                "identity": dict(self.identity),
                "governance": _display_value(self.governance),
                "preparation": dict(self.preparation),
            }
        )


class AlizDomainComposition:
    """Own passive domain lifecycles without exposing provider or storage handles."""

    def __init__(self, cognition: LocalCognitionDomain) -> None:
        self._language = LanguageDomain()
        self._cognition = cognition
        self._governance = GovernanceDomain()
        self._knowledge = KnowledgeDomain(resource_policy=KnowledgeResourcePolicy(self._governance))
        self._memory = MemoryDomain()
        self._learning = LearningDomain()
        self._neural = NeuralRuntime()
        self._external_runtime = DisabledExternalRuntime()
        self._external_planning = ExternalRuntimePlanningService()
        self._identity = IdentityDomain()
        self._state = AlizDomainState.CREATED
        self._lock = RLock()

    def start(self, *, memory_persistence_available: bool,
              identity: CoreIdentity | None = None,
              constitution_binding: ConstitutionTrustBinding | None = None,
              constitution_content: bytes | None = None,
              constitution_version: str | None = None,
              constitution_digest: str | None = None,
              owner_id: str | None = None) -> AlizDomainSnapshot:
        with self._lock:
            if self._state is AlizDomainState.READY:
                return self.snapshot
            try:
                self._identity.start()
                self._governance.start()
                if constitution_binding is not None:
                    if owner_id is None or constitution_content is None or constitution_version is None:
                        raise ValueError("Constitution binding requires current Core owner and document.")
                    self._governance.configure(binding=constitution_binding)
                    verified = self._governance.verify_constitution(
                        constitution_content, version=constitution_version, owner_id=owner_id)
                    if verified.restricted:
                        raise RuntimeError("Configured Constitution binding did not verify.")
                if identity is not None:
                    if owner_id is None or constitution_version is None or constitution_digest is None:
                        raise ValueError("Identity binding requires current Core owner and Constitution.")
                    self._identity.configure(identity, owner_id=owner_id,
                        constitution_version=constitution_version,
                        constitution_digest=constitution_digest,
                        authority_reference="Core.start:configured_owner_and_constitution")
                self._language.start()
                cognition = self._cognition.start()
                if cognition.state not in {"ready", "degraded"}:
                    raise RuntimeError("Cognition service failed to enter a runtime state.")
                self._knowledge.start()
                self._memory.start(persistence_available=memory_persistence_available)
                self._learning.start()
                self._neural.start()
                self._external_planning.start()
                self._state = AlizDomainState.READY
                return self.snapshot
            except Exception:
                self._stop_domains()
                self._state = AlizDomainState.STOPPED
                raise

    def stop(self) -> AlizDomainSnapshot:
        with self._lock:
            self._stop_domains()
            self._state = AlizDomainState.STOPPED
            return self.snapshot

    @property
    def snapshot(self) -> AlizDomainSnapshot:
        with self._lock:
            return AlizDomainSnapshot(
                self._state,
                self._language.snapshot.diagnostic(),
                self._cognition.snapshot.diagnostic(),
                self._knowledge.snapshot.diagnostic(),
                self._memory.snapshot.diagnostic(),
                self._learning.snapshot.diagnostic(),
                self._neural.snapshot.diagnostic(),
                self._external_runtime.snapshot,
                self._identity.snapshot.diagnostic(),
                self._governance.snapshot.diagnostic(),
                MappingProxyType({"neural": dict(self._neural.preparation.diagnostic()),
                                  "external": dict(self._external_planning.diagnostic())}),
            )

    def verify_constitution(self, content: bytes, *, version: str, owner_id: str):
        self._require_ready()
        return self._governance.verify_constitution(content, version=version, owner_id=owner_id)

    def mark_constitution_unavailable(self, reason: str):
        self._require_ready()
        return self._governance.mark_constitution_unavailable(reason)

    def recover_constitution(self, content: bytes, *, version: str, owner_id: str, recovery_reference: str):
        # Explicit Core-authenticated recovery is also available after failed startup.
        # Only Governance starts temporarily; no cognition, provider or execution runtime.
        with self._lock:
            stopped = self._state is not AlizDomainState.READY
            if stopped:
                self._governance.start()
            try:
                if not self._governance.snapshot.constitution.recovery_required:
                    return self._governance.verify_constitution(content, version=version, owner_id=owner_id)
                return self._governance.recover_constitution(content, version=version, owner_id=owner_id,
                                                            recovery_reference=recovery_reference)
            finally:
                if stopped:
                    self._governance.stop()

    def configure_identity(self, identity: CoreIdentity, binding: ConstitutionTrustBinding,
                           *, content: bytes, version: str, digest: str, owner_id: str) -> None:
        self._require_ready()
        self._governance.configure(binding=binding)
        if self._governance.verify_constitution(content, version=version, owner_id=owner_id).restricted:
            raise RuntimeError("Constitution binding does not match the active document.")
        self._identity.configure(identity, owner_id=owner_id, constitution_version=version,
            constitution_digest=digest, authority_reference=binding.authority_reference)

    def workspace(self, *, scope, require_authorized, lock):
        """Return the bounded, scope-fixed facade chosen by the owning Core."""
        from Aliz.workspace import ScopedAlizWorkspace
        self._require_ready()
        return ScopedAlizWorkspace(scope=scope, require_authorized=require_authorized,
            knowledge=self._knowledge, memory=self._memory, learning=self._learning,
            governance=self._governance, lock=lock)

    def process_language_input(self, language_input):
        """Run typed local stages; no provider dispatch or decision authority."""
        self._require_ready()
        return self._language.process_input(language_input)

    def communication(self, **configuration):
        """Compose one Core-authorized conversation with existing domain services."""
        from Aliz.communication import AlizCommunicationSession
        self._require_ready()
        return AlizCommunicationSession(language=self._language, **configuration)

    def verify_response_surface(self, plan: ResponsePlan, *, expected_text: str):
        self._require_ready()
        return self._language.verify_response(plan, expected_text=expected_text)

    def plan_response_content(self, *, request_id, meaning):
        self._require_ready()
        return self._language.plan_response_content(request_id=request_id, meaning=meaning)

    def realize_response_content(self, plan, *, candidate_text=None, reading=None):
        self._require_ready()
        return self._language.realize_response_content(plan, candidate_text=candidate_text, reading=reading)

    def prepare_language_input(
        self,
        *,
        request_id: str,
        source: str,
        communication_mode: str,
        text: str,
        conversation_id: str | None,
        requested_at: datetime | None = None,
    ) -> LanguagePreparation:
        self._require_ready()
        return self._language.prepare_input(
            request_id=request_id,
            source=source,
            modality=InputModality.from_communication_mode(communication_mode),
            text=text,
            conversation_id=conversation_id,
            requested_at=requested_at,
        )

    def prepare_language_response(
        self, *, request_id: str, text: str, origin: str
    ) -> tuple[ResponsePlan, MeaningDiff]:
        self._require_ready()
        return self._language.prepare_response(request_id=request_id, text=text, origin=origin)

    def respond_with_local_cognition(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        language: ResponseLanguage | None = None,
    ) -> HybridCognitionResult:
        self._require_ready()
        return self._cognition.respond_local(statements, language=language)

    def _require_ready(self) -> None:
        if self._state is not AlizDomainState.READY:
            raise RuntimeError("Alíz domain operations require READY state.")

    def _stop_domains(self) -> None:
        self._external_planning.stop()
        self._learning.stop()
        self._memory.stop()
        self._knowledge.stop()
        self._cognition.stop()
        self._language.stop()
        self._neural.stop()
        self._governance.stop()
        self._identity.stop()
