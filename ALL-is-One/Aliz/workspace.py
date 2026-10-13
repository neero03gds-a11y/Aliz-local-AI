"""Authenticated, fixed-scope access to Alíz's non-canonical framework.

Core constructs this facade from a verified principal and supplies a shared lock
and authorization callback. Resource eligibility is global; cleanup performed by
this facade is confined to its owner/project. Every knowledge read rechecks global
eligibility, so another workspace cannot keep using a revoked reviewed record.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from functools import wraps
import json
from threading import RLock
from typing import Callable, Mapping

from Aliz.resource_policy import KnowledgeResourcePolicy
from Governance.domain import GovernanceDomain
from Governance.resources import LicenseGrant, ResourceKey, ResourceRecord, ResourceReview, ResourceSpec, ResourceState, ResourceUse as GovernedUse
from Knowledge.domain import KnowledgeDomain
from Knowledge.framework import AccessScope, CandidateState, Concept, KnowledgeCandidate, KnowledgeClaim, Lexeme, RelationKind, ResourceUse, SemanticRelation, Sense, SourceStamp
from Knowledge.state import unpack
from Learning.domain import LearningDomain
from Learning.framework import CompetencyCase, ExecutionOutcome, LearningState, TeachingCandidate, TeachingRequest, TeacherRun, ValidationFinding, ValidationRun
from Memory.contracts import MemoryKind
from Memory.domain import MemoryDomain
from Memory.framework import MemoryEntry, MemoryEvidence, MemoryState


def _authorized(method):
    @wraps(method)
    def guarded(self, *args, **kwargs):
        with self._lock:
            self._require_authorized()
            result = method(self, *args, **kwargs)
            self._require_authorized()
            return result
    return guarded


@dataclass(frozen=True, slots=True)
class WorkspaceRevocation:
    resources: tuple[ResourceKey, ...]
    knowledge_ids: tuple[str, ...]
    memory_ids: tuple[str, ...]
    learning_ids: tuple[str, ...]


class ScopedAlizWorkspace:
    def __init__(self, *, scope: AccessScope, require_authorized: Callable[[], None],
                 knowledge: KnowledgeDomain, memory: MemoryDomain,
                 learning: LearningDomain, governance: GovernanceDomain,
                 lock=None) -> None:
        if type(scope) is not AccessScope or not callable(require_authorized):
            raise TypeError('Workspace needs a typed fixed scope and authorization guard.')
        if not isinstance(knowledge, KnowledgeDomain) or not isinstance(memory, MemoryDomain) or not isinstance(learning, LearningDomain) or not isinstance(governance, GovernanceDomain):
            raise TypeError('Workspace requires domain instances.')
        self._scope = scope
        self._require_authorized = require_authorized
        self._knowledge = knowledge
        self._memory = memory
        self._learning = learning
        self._governance = governance
        self._policy = KnowledgeResourcePolicy(governance)
        self._lock = lock if lock is not None else RLock()

    def _check_scope(self, value) -> None:
        if value.scope != self._scope:
            raise ValueError('Candidate scope does not match this workspace.')

    def _source_eligible(self, source: SourceStamp, purpose: ResourceUse) -> bool:
        return purpose in source.allowed_uses and self._policy.allows(source, purpose)

    def _usable(self, record_id: str, purpose: ResourceUse, visiting: set[str] | None = None) -> bool:
        visiting = set() if visiting is None else visiting
        if record_id in visiting:
            return False
        record = self._knowledge.registry.get(record_id, scope=self._scope)
        if record is None or record.state is not CandidateState.REVIEWED:
            return False
        if any(not self._source_eligible(s, purpose) for s in record.sources):
            return False
        visiting.add(record_id)
        try:
            return all(self._usable(dep, purpose, visiting) for dep in record.dependencies)
        finally:
            visiting.remove(record_id)

    def _reference_eligible(self, reference: str) -> bool:
        records = self._governance.resource_snapshot
        exact = [r for r in records if reference == f'{r.spec.key.resource_id}@{r.spec.key.version}']
        matches = exact or [r for r in records if reference == r.spec.key.resource_id]
        if matches:
            # A bare id with multiple versions is ambiguous evidence.
            return len(matches) == 1 and any(self._governance.can_use_resource(matches[0].spec.key, use) for use in (GovernedUse.READ, GovernedUse.KNOWLEDGE_INGESTION))
        knowledge = self._knowledge.registry.get(reference, scope=self._scope)
        learning = self._learning.workflow.get(reference, scope=self._scope)
        if knowledge is not None and not self._usable(reference, ResourceUse.REFERENCE):
            return False
        if learning is not None and (learning.state is not LearningState.REVIEWED or not self._teaching_eligible(learning)):
            return False
        return True

    def _teaching_eligible(self, candidate: TeachingCandidate) -> bool:
        return all(self._source_eligible(s, ResourceUse.TRAINING) for s in candidate.sources) and all(self._reference_eligible(d) for d in candidate.dependencies)

    @_authorized
    def register_source(self, source: SourceStamp, *, content: bytes) -> None:
        self._knowledge.registry.register_source(source, content=content)

    @_authorized
    def stage_knowledge(self, candidate: KnowledgeCandidate) -> KnowledgeCandidate:
        if not isinstance(candidate, KnowledgeCandidate):
            raise TypeError('Typed knowledge candidate required.')
        self._check_scope(candidate)
        return self._knowledge.registry.stage(candidate)

    @_authorized
    def validate_knowledge(self, record_id: str, *, purpose: ResourceUse = ResourceUse.REFERENCE) -> KnowledgeCandidate:
        if not isinstance(purpose, ResourceUse):
            raise ValueError('Typed resource use required.')
        record = self._knowledge.registry.get(record_id, scope=self._scope)
        if record is None:
            raise KeyError('No accessible knowledge candidate.')
        if any(not self._source_eligible(source, purpose) for source in record.sources):
            raise ValueError('Knowledge sources are not currently eligible.')
        return self._knowledge.registry.validate(record_id, scope=self._scope, purpose=purpose)

    @_authorized
    def review_knowledge(self, record_id: str, *, accept: bool, reason: str) -> KnowledgeCandidate:
        record = self._knowledge.registry.get(record_id, scope=self._scope)
        if record is None:
            raise KeyError('No accessible knowledge candidate.')
        if accept and any(not self._source_eligible(source, record.validation_purpose or ResourceUse.REFERENCE) for source in record.sources):
            raise ValueError('Knowledge sources are no longer eligible.')
        return self._knowledge.registry.review(record_id, scope=self._scope, reviewer_id=self._scope.owner_id, accept=accept, reason=reason)

    @_authorized
    def is_knowledge_usable(self, record_id: str, *, purpose: ResourceUse = ResourceUse.REFERENCE) -> bool:
        if not isinstance(purpose, ResourceUse):
            raise ValueError('Typed resource use required.')
        return self._usable(record_id, purpose)

    @_authorized
    def query_knowledge(self, *, purpose: ResourceUse = ResourceUse.REFERENCE) -> tuple[KnowledgeCandidate, ...]:
        if not isinstance(purpose, ResourceUse):
            raise ValueError('Typed resource use required.')
        return tuple(r for r in self._knowledge.registry.query(scope=self._scope, state=CandidateState.REVIEWED) if self._usable(r.record_id, purpose))

    @_authorized
    def audit_knowledge(self, *, state: CandidateState | None = None) -> tuple[KnowledgeCandidate, ...]:
        if state is not None and not isinstance(state, CandidateState):
            raise ValueError('Typed candidate state required.')
        return self._knowledge.registry.query(scope=self._scope, state=state)

    @_authorized
    def add_memory(self, *, kind: MemoryKind, summary: str, source_references: tuple[str, ...], created_at: datetime, expires_at: datetime | None = None, entry_id: str | None = None) -> MemoryEntry:
        if any(not self._reference_eligible(s) for s in source_references):
            raise ValueError('Memory source is no longer eligible or is ambiguous.')
        return self._memory.store.add(scope=self._scope, kind=kind, summary=summary, source_references=source_references, created_at=created_at, expires_at=expires_at, entry_id=entry_id)

    @_authorized
    def retrieve_memory(self, *, query: str = '', kind: MemoryKind | None = None, now: datetime | None = None, limit: int = 20, include_history: bool = False) -> tuple[MemoryEntry, ...]:
        records = self._memory.store.retrieve(scope=self._scope, query=query, kind=kind, now=now, limit=limit, include_history=include_history)
        return tuple(r for r in records if all(self._reference_eligible(s) for s in r.source_references + r.dependencies))

    @_authorized
    def correct_memory(self, entry_id: str, *, summary: str, source_reference: str, corrected_at: datetime) -> MemoryEntry:
        if not self._reference_eligible(source_reference):
            raise ValueError('Correction source is not eligible.')
        return self._memory.store.correct(entry_id, scope=self._scope, summary=summary, source_reference=source_reference, corrected_at=corrected_at)

    @_authorized
    def forget_memory(self, entry_id: str) -> tuple[str, ...]:
        return self._memory.store.forget(entry_id, scope=self._scope)

    @_authorized
    def consolidate_memory(self, entry_ids: tuple[str, ...], *, summary: str, created_at: datetime) -> MemoryEntry:
        # Check each input through the fixed-scope export, not a public raw store handle.
        state = self._memory.store.export_state(scope=self._scope)
        payload = self._decode_memory(state, state['sha256'])
        inputs = {r.entry_id: r for r in payload['entries']}
        if any(i not in inputs or any(not self._reference_eligible(s) for s in inputs[i].source_references + inputs[i].dependencies) for i in entry_ids):
            raise ValueError('Consolidation input unavailable in this workspace.')
        return self._memory.store.consolidate(entry_ids, scope=self._scope, summary=summary, created_at=created_at)

    @_authorized
    def stage_teaching(self, candidate: TeachingCandidate) -> TeachingCandidate:
        if not isinstance(candidate, TeachingCandidate):
            raise TypeError('Typed teaching candidate required.')
        self._check_scope(candidate)
        return self._learning.workflow.stage(candidate)

    @_authorized
    def teach(self, request: TeachingRequest, *, teacher_id: str, teacher: Callable[[TeachingRequest], TeachingCandidate]) -> TeacherRun:
        if not isinstance(request, TeachingRequest):
            raise TypeError('Typed teaching request required.')
        self._check_scope(request)
        return self._learning.workflow.teach(request, teacher_id=teacher_id, teacher=teacher)

    @_authorized
    def validate_teaching(self, candidate_id: str, *, validator_id: str, validator: Callable[[TeachingCandidate], ValidationFinding]) -> ValidationRun:
        candidate = self._learning.workflow.get(candidate_id, scope=self._scope)
        if candidate is None:
            raise KeyError('No accessible teaching candidate.')
        if not self._teaching_eligible(candidate):
            raise ValueError('Teaching source is not eligible for training.')
        def checked(candidate):
            result = validator(candidate)
            self._require_authorized()
            if not self._teaching_eligible(candidate):
                raise ValueError('Resource eligibility changed during validation.')
            return result
        return self._learning.workflow.validate(candidate_id, scope=self._scope, validator_id=validator_id, validator=checked)

    @_authorized
    def review_teaching(self, candidate_id: str, *, accept: bool, reason: str) -> TeachingCandidate:
        candidate = self._learning.workflow.get(candidate_id, scope=self._scope)
        if candidate is None:
            raise KeyError('No accessible teaching candidate.')
        if accept and not self._teaching_eligible(candidate):
            raise ValueError('Teaching source is no longer eligible.')
        return self._learning.workflow.review(candidate_id, scope=self._scope, reviewer_id=self._scope.owner_id, accept=accept, reason=reason)

    @_authorized
    def audit_teaching(self, *, state: LearningState | None = None) -> tuple[TeachingCandidate, ...]:
        return self._learning.workflow.queue(scope=self._scope, state=state)

    @_authorized
    def run_competency(self, case: CompetencyCase, *, backend_reference: str, execute: Callable[[str], str]):
        return self._learning.competencies.run(case, scope=self._scope, backend_reference=backend_reference, execute=execute)

    @_authorized
    def competency_results(self):
        return self._learning.competencies.results(scope=self._scope)

    @_authorized
    def discover_resource(self, spec: ResourceSpec) -> ResourceRecord:
        return self._governance.discover_resource(spec)

    @_authorized
    def stage_resource(self, key: ResourceKey, *, content: bytes) -> ResourceRecord:
        try:
            return self._governance.stage_resource(key, content=content)
        except ValueError:
            # Hash mismatch can revoke the resource and its dependents.
            self._propagate_revocation(key)
            raise

    @_authorized
    def register_license(self, grant: LicenseGrant) -> None:
        if not isinstance(grant, LicenseGrant) or grant.reviewer_id != self._scope.owner_id:
            raise ValueError('License review must be attributed to this workspace owner.')
        self._governance.register_license(grant)

    @_authorized
    def validate_resource(self, key: ResourceKey, *, review: ResourceReview) -> ResourceRecord:
        if not isinstance(review, ResourceReview) or review.reviewer_id != self._scope.owner_id:
            raise ValueError('Resource review must be attributed to this workspace owner.')
        return self._governance.validate_resource(key, review=review)

    @_authorized
    def activate_resource(self, key: ResourceKey) -> ResourceRecord:
        return self._governance.activate_resource(key)

    def _propagate_revocation(self, key: ResourceKey) -> WorkspaceRevocation:
        records = self._governance.resource_snapshot
        affected = {key}
        while True:
            more = {r.spec.key for r in records if any(dep.key in affected for dep in r.spec.all_dependencies)}
            if more <= affected:
                break
            affected |= more
        revoked = {r.spec.key for r in records if r.spec.key in affected and r.state is ResourceState.REVOKED}
        knowledge_ids, memory_ids, learning_ids = set(), set(), set()
        for record in self._knowledge.registry.query(scope=self._scope):
            if any(ResourceKey(s.source_id, s.version) in revoked or any(s.license_reference == f'{k.resource_id}@{k.version}' for k in revoked) for s in record.sources):
                knowledge_ids.update(self._knowledge.registry.revoke(record.record_id, scope=self._scope, reason='governance_resource_revoked'))
        # Versioned refs are exact. Unversioned references are conservatively invalidated.
        references = knowledge_ids | {f'{k.resource_id}@{k.version}' for k in revoked} | {k.resource_id for k in revoked}
        for reference in sorted(references):
            memory_ids.update(self._memory.store.revoke_dependency(reference, scope=self._scope))
        for candidate in self._learning.workflow.queue(scope=self._scope):
            if set(candidate.dependencies).intersection(references) or any(ResourceKey(s.source_id, s.version) in revoked or any(s.license_reference == f'{k.resource_id}@{k.version}' for k in revoked) for s in candidate.sources):
                learning_ids.update(self._learning.workflow.revoke_dependency(candidate.candidate_id, scope=self._scope))
        # Memory may also depend on a learned proposal ID.
        for identifier in sorted(learning_ids):
            memory_ids.update(self._memory.store.revoke_dependency(identifier, scope=self._scope))
        return WorkspaceRevocation(tuple(sorted(revoked)), tuple(sorted(knowledge_ids)), tuple(sorted(memory_ids)), tuple(sorted(learning_ids)))

    @_authorized
    def revoke_resource(self, key: ResourceKey, *, reason: str) -> WorkspaceRevocation:
        self._governance.revoke_resource(key, reason=reason)
        return self._propagate_revocation(key)

    @_authorized
    def revoke_license(self, key: ResourceKey, *, reason: str) -> WorkspaceRevocation:
        """Revoke a resource's reviewed license grant. For a license artifact use revoke_resource."""
        self._governance.revoke_license(key, reason=reason)
        return self._propagate_revocation(key)

    def _service(self, domain: str):
        services = {'knowledge': self._knowledge.registry, 'memory': self._memory.store, 'learning': self._learning.workflow, 'competencies': self._learning.competencies}
        if not isinstance(domain, str) or domain not in services:
            raise ValueError('Unknown workspace checkpoint domain.')
        return services[domain]

    def _decode_memory(self, state, digest):
        types = {c.__name__: c for c in (AccessScope, MemoryEntry, MemoryState, MemoryEvidence, MemoryKind)}
        return unpack(state, 'memory', self._scope, digest, types)

    @_authorized
    def export_state(self, domain: str) -> dict:
        return self._service(domain).export_state(scope=self._scope)

    @_authorized
    def restore_state(self, domain: str, state: Mapping[str, object], *, expected_checksum: str) -> None:
        service = self._service(domain)
        # Freeze caller-owned mutable JSON before repeated integrity/eligibility checks.
        copied = json.loads(json.dumps(state, allow_nan=False))
        if domain == 'knowledge':
            types = {c.__name__: c for c in (AccessScope, SourceStamp, ResourceUse, KnowledgeClaim, Concept, SemanticRelation, RelationKind, Lexeme, Sense, CandidateState, KnowledgeCandidate)}
            payload = unpack(copied, 'knowledge', self._scope, expected_checksum, types)
            for record in payload.get('records', ()):
                if not isinstance(record, KnowledgeCandidate):
                    raise ValueError('Invalid knowledge checkpoint record.')
                if record.state in (CandidateState.VALIDATED, CandidateState.REVIEWED) and any(not self._source_eligible(s, record.validation_purpose or ResourceUse.REFERENCE) for s in record.sources):
                    raise ValueError('Checkpoint would restore ineligible knowledge.')
        elif domain == 'memory':
            payload = self._decode_memory(copied, expected_checksum)
            for record in payload.get('entries', ()):
                if not isinstance(record, MemoryEntry):
                    raise ValueError('Invalid memory checkpoint record.')
                if record.state is MemoryState.ACTIVE and any(not self._reference_eligible(s) for s in record.source_references + record.dependencies):
                    raise ValueError('Checkpoint would restore ineligible memory.')
        elif domain == 'learning':
            types = {c.__name__: c for c in (AccessScope, SourceStamp, ResourceUse, TeachingCandidate, LearningState, ValidationRun, ValidationFinding, ExecutionOutcome, TeacherRun)}
            payload = unpack(copied, 'learning', self._scope, expected_checksum, types)
            for candidate in payload.get('candidates', ()):
                if not isinstance(candidate, TeachingCandidate):
                    raise ValueError('Invalid learning checkpoint record.')
                if candidate.state in (LearningState.VALIDATED, LearningState.REVIEWED) and not self._teaching_eligible(candidate):
                    raise ValueError('Checkpoint would restore ineligible teaching.')
        service.restore_state(copied, scope=self._scope, expected_checksum=expected_checksum)
