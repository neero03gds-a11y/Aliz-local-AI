"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone
from types import MappingProxyType
from Core.cognition_evidence import CognitionStatement
from Core.cognition_orchestrator import CognitionOrchestrationResult
from Core.provider_escalation import ProviderEscalationPolicy, ProviderEscalationRequest
from Core.response_composition import ResponseLanguage
from Core.foundation_knowledge_cognition_router import FoundationKnowledgeRouteResult
from Core.canonical_source_selection import CanonicalSourceSelection
from Core.canonical_record_lifecycle import CanonicalLifecycleAction, CanonicalRecordLifecycleProposal
from Core.canonical_knowledge_review import CanonicalKnowledgeReviewView
from Core.knowledge_query import KnowledgeQuery
from Core.local_answer_pipeline import LocalAnswerPipelineResult
from Core.local_response_confidence import LocalResponseConfidencePolicy
from Core.user_vocabulary import UserVocabularyEntry, VocabularyTargetKind
from Core.records import AccessScope, KnowledgeRecord, Provenance, RecordMetadata, RecordType, Retention, Sensitivity
from Core.storage import StorageStatus
from Core.lifecycle_state import CoreState


class KnowledgeCoreFacade:
    def describe_foundation_knowledge(self) -> Mapping[str, object]:
        """Return readiness metadata only; knowledge payload remains behind explicit queries."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge inspection requires READY Core state.")
            if self._foundation_knowledge is None:
                return MappingProxyType({"status": "not_configured", "read_only": True})
            return self._foundation_knowledge.diagnostic()

    def foundation_knowledge_statement(self, knowledge_id: str, *, locale: str = "hu") -> str | None:
        """Return one explicit localized statement without provider or execution access."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge query requires READY Core state.")
            if self._foundation_knowledge is None:
                return None
            return self._foundation_knowledge.localized_statement(knowledge_id, locale=locale)

    def respond_from_foundation_knowledge(self, knowledge_id: str, *, locale: str = "hu"):
        """Compose one deterministic local response from exact Foundation Knowledge."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge response requires READY Core state.")
            service = self._foundation_knowledge_responses
        if service is None:
            raise RuntimeError("Foundation Knowledge response service is not configured.")
        return service.respond(knowledge_id, locale=locale)

    def route_foundation_knowledge_cognition(
        self, knowledge_id: str, *, locale: str = "hu",
        escalation_request: ProviderEscalationRequest | None = None,
        escalation_policy: ProviderEscalationPolicy | None = None,
    ) -> FoundationKnowledgeRouteResult:
        """Route one exact knowledge id through local cognition and optional handoff policy."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge cognition requires READY Core state.")
            router = self._foundation_knowledge_router
        if router is None:
            raise RuntimeError("Foundation Knowledge cognition is not configured.")
        return router.route(
            knowledge_id, locale=locale, escalation_request=escalation_request,
            escalation_policy=escalation_policy,
        )

    def describe_foundation_knowledge_dashboard(self) -> Mapping[str, object]:
        """Return the preverified payload-free Dashboard snapshot, if configured."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Foundation Knowledge Dashboard requires READY Core state.")
            if self._foundation_knowledge_dashboard is None:
                return MappingProxyType({"status": "not_configured", "contains_payload": False})
            return self._foundation_knowledge_dashboard

    def read_canonical_learning(
        self,
        record_ids: tuple[str, ...],
        *,
        requester_id: str,
    ) -> tuple[CognitionStatement, ...]:
        """Read explicitly selected, reviewed canonical learning into Cognition."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical learning reads require READY Core state.")
        return self._canonical_learning_intake.read(
            record_ids,
            requester_id=requester_id,
        )

    def respond_from_canonical_sources(
        self,
        selection: CanonicalSourceSelection,
        *,
        subject_id: str,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> CognitionOrchestrationResult:
        """Compose a provider-free answer from explicitly selected local records."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Local knowledge responses require READY Core state.")
        return self._local_knowledge_responses.respond(
            selection,
            subject_id=subject_id,
            language=language,
        )

    def propose_canonical_record_lifecycle(
        self,
        *,
        record_id: str,
        requester_id: str,
        action: CanonicalLifecycleAction,
        replacement_value: object | None = None,
        expires_at: datetime | None = None,
    ) -> CanonicalRecordLifecycleProposal:
        """Prepare a visible lifecycle proposal; this does not mutate Storage."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical lifecycle review requires READY Core state.")
        return self._canonical_record_lifecycle.propose(
            record_id=record_id,
            requester_id=requester_id,
            action=action,
            replacement_value=replacement_value,
            expires_at=expires_at,
        )

    def describe_canonical_knowledge(
        self,
        record_id: str,
        *,
        requester_id: str,
    ) -> CanonicalKnowledgeReviewView:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Canonical knowledge review requires READY Core state.")
        return self._canonical_knowledge_reviews.view(record_id, requester_id=requester_id)

    def answer_knowledge_query(
        self,
        query: KnowledgeQuery,
        *,
        confidence_policy: LocalResponseConfidencePolicy = LocalResponseConfidencePolicy(),
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> LocalAnswerPipelineResult:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Knowledge queries require READY Core state.")
        return self._local_answer_pipeline.run(
            query,
            confidence_policy=confidence_policy,
            language=language,
        )

    def teach_user_vocabulary_alias(
        self, alias: str, canonical_name: str, target_kind: VocabularyTargetKind
    ) -> UserVocabularyEntry:
        """Accept only an explicit alias for a currently verified local target."""
        if target_kind is not VocabularyTargetKind.APPLICATION:
            raise ValueError("Only application aliases are implemented in this foundation.")
        with self._lock:
            if self._state is not CoreState.READY or self._storage is None or self._storage.info.status is not StorageStatus.READY:
                raise RuntimeError("Persistent local vocabulary requires a ready encrypted local store.")
            if not self._identities.is_configured:
                raise RuntimeError("Persistent local vocabulary requires a configured local owner.")
        existing = self._user_vocabulary.resolve(alias, target_kind)
        if existing is not None:
            if self._normalise_application_name(existing.canonical_name) != self._normalise_application_name(canonical_name):
                raise ValueError("Forget the existing alias before assigning it to another target.")
            return existing
        matches = self.find_known_applications(canonical_name)
        canonical = next(
            (item["name"] for item in matches if self._normalise_application_name(item["name"]) == self._normalise_application_name(canonical_name)),
            None,
        )
        if canonical is None:
            raise ValueError("Vocabulary aliases require an exact Platform-discovered application name.")
        record = KnowledgeRecord(
            RecordMetadata(
                RecordType.KNOWLEDGE, self._identities.owner.id, "user_vocabulary",
                Sensitivity.PERSONAL, Retention.UNTIL_DELETED,
                Provenance("explicit_user_teaching"), AccessScope.PRIVATE,
            ),
            {"schema": "user_vocabulary_alias.v1", "alias": alias.strip(),
             "canonical_name": canonical, "target_kind": target_kind.value},
            "explicit_user_teaching", datetime.now(timezone.utc),
        )
        self._records.add(record)
        try:
            self.persist_record(record)
        except Exception:
            self._records.delete(record.metadata.id, self._identities.owner.id)
            raise
        return self._user_vocabulary.teach(alias, canonical, target_kind, record_id=record.metadata.id)

    def resolve_user_vocabulary_alias(
        self, alias: str, target_kind: VocabularyTargetKind
    ) -> UserVocabularyEntry | None:
        """Return a user-confirmed alias; callers must still re-query Platform facts."""
        return self._user_vocabulary.resolve(alias, target_kind)

    def describe_user_vocabulary(
        self, target_kind: VocabularyTargetKind | None = None
    ) -> tuple[UserVocabularyEntry, ...]:
        return self._user_vocabulary.list(target_kind)

    def forget_user_vocabulary_alias(self, alias: str, target_kind: VocabularyTargetKind) -> bool:
        """Delete one owner-controlled alias from the encrypted local store."""
        entry = self._user_vocabulary.resolve(alias, target_kind)
        if entry is None:
            return False
        if self._storage is None or self._storage.info.status is not StorageStatus.READY or entry.record_id is None:
            raise RuntimeError("Persistent local vocabulary is not ready.")
        if not self._storage.delete_record(entry.record_id):
            return False
        self._records.delete(entry.record_id, self._identities.owner.id)
        self._user_vocabulary.forget_entry(alias, target_kind)
        return True
