"""Explicit teacher/validator/reviewer workflow and executed competency records.

Adapters are supplied by the caller. This module performs no provider discovery,
network access, training, imports of teaching material, or canonical writes.
"""
from __future__ import annotations
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from enum import StrEnum
from hashlib import sha256
import json
from time import perf_counter
from types import MappingProxyType
from typing import Callable, Mapping
from uuid import uuid4

from Knowledge.framework import AccessScope, SourceStamp, ResourceUse, text
from Knowledge.state import StoragePort, assert_acyclic, encode, envelope, unpack


class LearningState(StrEnum):
    STAGED = 'staged'
    VALIDATED = 'validated'
    REVIEWED = 'reviewed'
    REJECTED = 'rejected'
    REVOKED = 'revoked'


@dataclass(frozen=True, slots=True)
class TeachingRequest:
    request_id: str
    scope: AccessScope
    topic: str
    question: str

    def __post_init__(self):
        for value in (self.request_id, self.topic, self.question):
            text(value, 'Teaching request')
        if not isinstance(self.scope, AccessScope):
            raise ValueError('Typed teaching scope required.')


@dataclass(frozen=True, slots=True)
class TeachingCandidate:
    candidate_id: str
    scope: AccessScope
    subject: str
    predicate: str
    value: str
    sources: tuple[SourceStamp, ...]
    proposed_by: str
    dependencies: tuple[str, ...] = ()
    state: LearningState = LearningState.STAGED
    reviewed_by: str | None = None
    review_reason: str | None = None

    def __post_init__(self):
        for value in (self.candidate_id, self.subject, self.predicate, self.value, self.proposed_by):
            text(value, 'Teaching candidate')
        if not isinstance(self.scope, AccessScope) or not isinstance(self.state, LearningState):
            raise ValueError('Typed teaching scope and state required.')
        if not isinstance(self.sources, tuple) or not self.sources or any(not isinstance(x, SourceStamp) for x in self.sources):
            raise ValueError('Teaching needs explicit versioned provenance.')
        if not isinstance(self.dependencies, tuple) or any(not isinstance(x, str) or not x.strip() for x in self.dependencies) or self.candidate_id in self.dependencies or len(set(self.dependencies)) != len(self.dependencies):
            raise ValueError('Invalid learning dependency identifiers.')
        for value in (self.reviewed_by, self.review_reason):
            if value is not None:
                text(value, 'Review metadata')

    @property
    def canonical(self):
        return False

    @property
    def content_digest(self):
        body = encode(replace(self, state=LearningState.STAGED, reviewed_by=None, review_reason=None))
        return sha256(json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()


@dataclass(frozen=True, slots=True)
class ValidationFinding:
    passed: bool
    evidence_references: tuple[str, ...]
    reason: str

    def __post_init__(self):
        text(self.reason, 'Validation reason')
        if type(self.passed) is not bool or not isinstance(self.evidence_references, tuple) or not self.evidence_references or any(not isinstance(x, str) or not x.strip() for x in self.evidence_references):
            raise ValueError('Validation needs an explicit outcome and evidence references.')


class ExecutionOutcome(StrEnum):
    PASSED = 'passed'
    FAILED = 'failed'
    ERROR = 'error'


@dataclass(frozen=True, slots=True)
class ValidationRun:
    run_id: str
    candidate_id: str
    candidate_digest: str
    scope: AccessScope
    validator_id: str
    outcome: ExecutionOutcome
    finding: ValidationFinding | None
    executed_at: datetime
    elapsed_seconds: float
    error_type: str | None = None

    def __post_init__(self):
        for value in (self.run_id, self.candidate_id, self.candidate_digest, self.validator_id):
            text(value, 'Validation run')
        if not isinstance(self.scope, AccessScope) or not isinstance(self.outcome, ExecutionOutcome) or not isinstance(self.executed_at, datetime) or self.executed_at.tzinfo is None:
            raise ValueError('Invalid validation run metadata.')
        if type(self.elapsed_seconds) not in (int, float) or not 0 <= self.elapsed_seconds < float('inf'):
            raise ValueError('Invalid validation duration.')
        if self.outcome is ExecutionOutcome.ERROR:
            if self.finding is not None or not self.error_type:
                raise ValueError('Errored validation cannot have a finding.')
        elif not isinstance(self.finding, ValidationFinding) or (self.outcome is ExecutionOutcome.PASSED) != self.finding.passed or self.error_type is not None:
            raise ValueError('Validation outcome contradicts its actual finding.')


@dataclass(frozen=True, slots=True)
class TeacherRun:
    request_id: str
    scope: AccessScope
    teacher_id: str
    candidate_id: str | None
    executed_at: datetime
    error_type: str | None = None

    def __post_init__(self):
        for value in (self.request_id, self.teacher_id):
            text(value, 'Teacher run')
        if not isinstance(self.scope, AccessScope) or not isinstance(self.executed_at, datetime) or self.executed_at.tzinfo is None:
            raise ValueError('Invalid teacher run metadata.')
        if (self.candidate_id is None) == (self.error_type is None):
            raise ValueError('Teacher run must report a candidate or an error.')


class LearningWorkflow:
    def __init__(self, require_ready: Callable[[], None]):
        self._guard = require_ready
        self._candidates: dict[str, TeachingCandidate] = {}
        self._validations: dict[str, ValidationRun] = {}
        self._validation_history: list[ValidationRun] = []
        self._teacher_runs: list[TeacherRun] = []
        self._revoked_dependencies: set[tuple[AccessScope, str]] = set()
        self._generation = 0

    def reset(self):
        self._generation += 1
        self._candidates.clear()
        self._validations.clear()
        self._validation_history.clear()
        self._teacher_runs.clear()
        self._revoked_dependencies.clear()

    def stage(self, candidate: TeachingCandidate) -> TeachingCandidate:
        self._guard()
        if not isinstance(candidate, TeachingCandidate) or candidate.state is not LearningState.STAGED or candidate.reviewed_by is not None or candidate.review_reason is not None:
            raise ValueError('Only fresh teaching candidates may enter staging.')
        if candidate.candidate_id in self._candidates or (candidate.scope, candidate.candidate_id) in self._revoked_dependencies:
            raise ValueError('Candidate IDs cannot be reused.')
        if any((candidate.scope, dep) in self._revoked_dependencies for dep in candidate.dependencies) or any((candidate.scope, s.source_id) in self._revoked_dependencies for s in candidate.sources):
            raise ValueError('Candidate depends on revoked evidence.')
        self._candidates[candidate.candidate_id] = candidate
        return candidate

    def teach(self, request: TeachingRequest, *, teacher_id: str, teacher: Callable[[TeachingRequest], TeachingCandidate]) -> TeacherRun:
        self._guard()
        text(teacher_id, 'Teacher')
        if not isinstance(request, TeachingRequest):
            raise ValueError('Typed teaching request required.')
        generation = self._generation
        try:
            candidate = teacher(request)
            self._guard()
            if self._generation != generation:
                raise RuntimeError('Teaching session changed during execution.')
            if not isinstance(candidate, TeachingCandidate) or candidate.scope != request.scope or candidate.proposed_by != teacher_id:
                raise ValueError('Teacher output scope or provenance mismatch.')
            self.stage(candidate)
            run = TeacherRun(request.request_id, request.scope, teacher_id, candidate.candidate_id, datetime.now(timezone.utc))
        except Exception as error:
            self._guard()
            if self._generation != generation:
                raise RuntimeError('Teaching session changed during execution.') from error
            run = TeacherRun(request.request_id, request.scope, teacher_id, None, datetime.now(timezone.utc), type(error).__name__)
        self._teacher_runs.append(run)
        return run

    def get(self, candidate_id: str, *, scope: AccessScope) -> TeachingCandidate | None:
        self._guard()
        candidate = self._candidates.get(candidate_id)
        return candidate if candidate is not None and candidate.scope == scope else None

    def _require(self, candidate_id, scope):
        candidate = self.get(candidate_id, scope=scope)
        if candidate is None:
            raise KeyError('No accessible teaching candidate.')
        return candidate

    def queue(self, *, scope: AccessScope, state: LearningState | None = None) -> tuple[TeachingCandidate, ...]:
        self._guard()
        return tuple(c for c in self._candidates.values() if c.scope == scope and (state is None or c.state is state))

    def validate(self, candidate_id: str, *, scope: AccessScope, validator_id: str, validator: Callable[[TeachingCandidate], ValidationFinding]) -> ValidationRun:
        self._guard()
        text(validator_id, 'Validator')
        candidate = self._require(candidate_id, scope)
        if candidate.state not in (LearningState.STAGED, LearningState.VALIDATED) or validator_id == candidate.proposed_by:
            raise ValueError('Validation needs a staged candidate and an independent validator.')
        generation = self._generation
        started = perf_counter()
        finding = None
        error_type = None
        try:
            if any(ResourceUse.TRAINING not in s.allowed_uses for s in candidate.sources):
                finding = ValidationFinding(False, tuple(s.source_id for s in candidate.sources), 'training_use_not_allowed')
            elif any(d not in self._candidates or self._candidates[d].scope != scope or self._candidates[d].state is not LearningState.REVIEWED for d in candidate.dependencies):
                finding = ValidationFinding(False, candidate.dependencies, 'dependency_not_reviewed_or_accessible')
            else:
                finding = validator(candidate)
            if not isinstance(finding, ValidationFinding):
                raise ValueError('Validator must return a typed finding.')
            outcome = ExecutionOutcome.PASSED if finding.passed else ExecutionOutcome.FAILED
        except Exception as error:
            finding = None
            outcome = ExecutionOutcome.ERROR
            error_type = type(error).__name__
        self._guard()
        # A callback may have invalidated/replaced the candidate. Never promote stale data.
        current = self._require(candidate_id, scope)
        if (self._generation != generation or current != candidate
                or any((scope, d) in self._revoked_dependencies for d in candidate.dependencies)
                or (outcome is ExecutionOutcome.PASSED and any(d not in self._candidates or self._candidates[d].scope != scope or self._candidates[d].state is not LearningState.REVIEWED for d in candidate.dependencies))):
            raise ValueError('Candidate changed during validation.')
        run = ValidationRun(str(uuid4()), candidate_id, candidate.content_digest, scope, validator_id, outcome, finding, datetime.now(timezone.utc), perf_counter() - started, error_type)
        self._validations[candidate_id] = run
        self._validation_history.append(run)
        self._candidates[candidate_id] = replace(candidate, state=LearningState.VALIDATED if outcome is ExecutionOutcome.PASSED else LearningState.STAGED)
        return run

    def review(self, candidate_id: str, *, scope: AccessScope, reviewer_id: str, accept: bool, reason: str) -> TeachingCandidate:
        self._guard()
        text(reviewer_id, 'Reviewer')
        text(reason, 'Review reason')
        candidate = self._require(candidate_id, scope)
        run = self._validations.get(candidate_id)
        if type(accept) is not bool or candidate.state is not LearningState.VALIDATED or reviewer_id == candidate.proposed_by or run is None or run.outcome is not ExecutionOutcome.PASSED or run.candidate_digest != candidate.content_digest:
            raise ValueError('Review requires independent review and a passed current validation execution.')
        if any((scope, d) in self._revoked_dependencies for d in candidate.dependencies):
            raise ValueError('Revoked dependency blocks review.')
        if any(d not in self._candidates or self._candidates[d].scope != scope or self._candidates[d].state is not LearningState.REVIEWED for d in candidate.dependencies):
            raise ValueError('Unreviewed dependency blocks review.')
        result = replace(candidate, state=LearningState.REVIEWED if accept else LearningState.REJECTED, reviewed_by=reviewer_id, review_reason=reason)
        self._candidates[candidate_id] = result
        return result

    def revoke_dependency(self, dependency: str, *, scope: AccessScope) -> tuple[str, ...]:
        self._guard()
        text(dependency, 'Revoked dependency')
        affected = {dependency}
        changed = set()
        while True:
            more = {c.candidate_id for c in self._candidates.values() if c.scope == scope and (c.candidate_id in affected or affected.intersection(c.dependencies) or any(s.source_id in affected for s in c.sources))} - changed
            if not more:
                break
            changed |= more
            affected |= more
        for identifier in changed:
            self._candidates[identifier] = replace(self._candidates[identifier], state=LearningState.REVOKED, review_reason='dependency_revoked')
        self._revoked_dependencies.update((scope, dep) for dep in affected)
        return tuple(sorted(changed))

    def validation_runs(self, *, scope: AccessScope) -> tuple[ValidationRun, ...]:
        self._guard()
        return tuple(v for v in self._validation_history if v.scope == scope)

    def teacher_runs(self, *, scope: AccessScope) -> tuple[TeacherRun, ...]:
        self._guard()
        return tuple(t for t in self._teacher_runs if t.scope == scope)

    def export_state(self, *, scope: AccessScope) -> dict:
        self._guard()
        return envelope('learning', scope, {'candidates': tuple(c for c in self._candidates.values() if c.scope == scope), 'validations': tuple(v for v in self._validation_history if v.scope == scope), 'teacher_runs': tuple(t for t in self._teacher_runs if t.scope == scope), 'revoked': tuple(sorted(d for s, d in self._revoked_dependencies if s == scope))})

    def restore_state(self, state: Mapping[str, object], *, scope: AccessScope, expected_checksum: str) -> None:
        self._guard()
        types = {c.__name__: c for c in (AccessScope, SourceStamp, ResourceUse, TeachingCandidate, LearningState, ValidationRun, ValidationFinding, ExecutionOutcome, TeacherRun)}
        payload = unpack(state, 'learning', scope, expected_checksum, types)
        if set(payload) != {'candidates', 'validations', 'teacher_runs', 'revoked'} or any(not isinstance(x, tuple) for x in payload.values()):
            raise ValueError('Invalid learning checkpoint payload.')
        candidates, validations, teachers, revoked = (payload[k] for k in ('candidates', 'validations', 'teacher_runs', 'revoked'))
        for values, cls in ((candidates, TeachingCandidate), (validations, ValidationRun), (teachers, TeacherRun)):
            if any(not isinstance(x, cls) or x.scope != scope for x in values):
                raise ValueError('Learning checkpoint scope/type mismatch.')
        if len({c.candidate_id for c in candidates}) != len(candidates) or len({v.run_id for v in validations}) != len(validations) or any(not isinstance(d, str) or not d.strip() for d in revoked):
            raise ValueError('Invalid checkpoint identifiers.')
        incoming = {c.candidate_id: c for c in candidates}
        runs = {v.candidate_id: v for v in validations}
        revoked_set = set(revoked) | {d for s, d in self._revoked_dependencies if s == scope}
        for c in candidates:
            existing = self._candidates.get(c.candidate_id)
            if existing is not None and existing.scope != scope:
                raise ValueError('Cross-scope ID collision.')
            if c.state is not LearningState.REVOKED and (c.candidate_id in revoked_set or revoked_set.intersection(c.dependencies) or any(s.source_id in revoked_set for s in c.sources)):
                raise ValueError('Checkpoint would reactivate revoked learning.')
            run = runs.get(c.candidate_id)
            if c.state in (LearningState.VALIDATED, LearningState.REVIEWED, LearningState.REJECTED) and any(d not in incoming or incoming[d].state is not LearningState.REVIEWED for d in c.dependencies):
                raise ValueError('Missing reviewed learning dependency.')
            if c.state in (LearningState.VALIDATED, LearningState.REVIEWED, LearningState.REJECTED) and (run is None or run.outcome is not ExecutionOutcome.PASSED or run.candidate_digest != c.content_digest or run.validator_id == c.proposed_by):
                raise ValueError('Missing independent passed validation.')
            if c.state in (LearningState.REVIEWED, LearningState.REJECTED) and (not c.reviewed_by or not c.review_reason or c.reviewed_by == c.proposed_by):
                raise ValueError('Missing independent review.')
        if any(v.candidate_id not in incoming or v.candidate_digest != incoming[v.candidate_id].content_digest for v in validations) or any(t.candidate_id is not None and t.candidate_id not in incoming for t in teachers):
            raise ValueError('Dangling execution result.')
        assert_acyclic({c.candidate_id: c.dependencies for c in candidates})
        self._candidates = {**{i: c for i, c in self._candidates.items() if c.scope != scope}, **incoming}
        self._validations = {**{i: v for i, v in self._validations.items() if v.scope != scope}, **runs}
        self._validation_history = [v for v in self._validation_history if v.scope != scope] + list(validations)
        self._teacher_runs = [t for t in self._teacher_runs if t.scope != scope] + list(teachers)
        self._revoked_dependencies.update((scope, d) for d in revoked)
        self._generation += 1

    def checkpoint(self, port: StoragePort, key: str, *, scope: AccessScope) -> str:
        text(key, 'Storage key')
        state = self.export_state(scope=scope)
        port.save(key, state)
        return state['sha256']

    def restore_checkpoint(self, port: StoragePort, key: str, *, scope: AccessScope, expected_checksum: str) -> None:
        self._guard()
        text(key, 'Storage key')
        self.restore_state(port.load(key), scope=scope, expected_checksum=expected_checksum)

    @property
    def diagnostic(self):
        return MappingProxyType({'candidate_count': len(self._candidates), 'validation_execution_count': len(self._validation_history), 'teacher_execution_count': len(self._teacher_runs), 'reviewed_count': sum(c.state is LearningState.REVIEWED for c in self._candidates.values()), 'canonical_write_enabled': False, 'training_executed': False})


@dataclass(frozen=True, slots=True)
class CompetencyCase:
    case_id: str
    capability: str
    input_text: str
    expected_output: str
    oracle_reference: str
    critical: bool = False

    def __post_init__(self):
        for value in (self.case_id, self.capability, self.input_text, self.expected_output, self.oracle_reference):
            text(value, 'Competency case')
        if type(self.critical) is not bool:
            raise ValueError('Critical flag must be boolean.')


@dataclass(frozen=True, slots=True)
class CompetencyResult:
    run_id: str
    scope: AccessScope
    case: CompetencyCase
    backend_reference: str
    actual_output: str | None
    outcome: ExecutionOutcome
    executed_at: datetime
    error_type: str | None = None

    def __post_init__(self):
        text(self.run_id, 'Run ID')
        text(self.backend_reference, 'Backend reference')
        if not isinstance(self.scope, AccessScope) or not isinstance(self.case, CompetencyCase) or not isinstance(self.outcome, ExecutionOutcome) or not isinstance(self.executed_at, datetime) or self.executed_at.tzinfo is None:
            raise ValueError('Invalid competency result metadata.')
        if self.outcome is ExecutionOutcome.ERROR:
            if self.actual_output is not None or not self.error_type:
                raise ValueError('Errored competency must expose no invented actual output.')
        elif not isinstance(self.actual_output, str) or self.error_type is not None or (self.outcome is ExecutionOutcome.PASSED) != (self.actual_output == self.case.expected_output):
            raise ValueError('Competency result contradicts actual/expected comparison.')


class CompetencyRunner:
    def __init__(self, require_ready: Callable[[], None]):
        self._guard = require_ready
        self._results: list[CompetencyResult] = []
        self._generation = 0

    def reset(self):
        self._generation += 1
        self._results.clear()

    def run(self, case: CompetencyCase, *, scope: AccessScope, backend_reference: str, execute: Callable[[str], str]) -> CompetencyResult:
        self._guard()
        if not isinstance(case, CompetencyCase) or not isinstance(scope, AccessScope):
            raise ValueError('Typed case and scope required.')
        text(backend_reference, 'Backend reference')
        actual = None
        error_type = None
        generation = self._generation
        try:
            actual = execute(case.input_text)
            if not isinstance(actual, str):
                raise ValueError('Competency backend must return text.')
            outcome = ExecutionOutcome.PASSED if actual == case.expected_output else ExecutionOutcome.FAILED
        except Exception as error:
            actual = None
            outcome = ExecutionOutcome.ERROR
            error_type = type(error).__name__
        self._guard()
        if self._generation != generation:
            raise RuntimeError('Competency session changed during execution.')
        result = CompetencyResult(str(uuid4()), scope, case, backend_reference, actual, outcome, datetime.now(timezone.utc), error_type)
        self._results.append(result)
        return result

    def results(self, *, scope: AccessScope) -> tuple[CompetencyResult, ...]:
        self._guard()
        return tuple(r for r in self._results if r.scope == scope)

    def export_state(self, *, scope: AccessScope):
        self._guard()
        return envelope('competencies', scope, {'results': self.results(scope=scope)})

    def restore_state(self, state: Mapping[str, object], *, scope: AccessScope, expected_checksum: str):
        self._guard()
        types = {c.__name__: c for c in (AccessScope, CompetencyCase, CompetencyResult, ExecutionOutcome)}
        payload = unpack(state, 'competencies', scope, expected_checksum, types)
        if set(payload) != {'results'} or not isinstance(payload['results'], tuple) or any(not isinstance(r, CompetencyResult) or r.scope != scope for r in payload['results']):
            raise ValueError('Invalid competency checkpoint.')
        results = payload['results']
        if len({r.run_id for r in results}) != len(results):
            raise ValueError('Duplicate competency run ID.')
        other_ids = {r.run_id for r in self._results if r.scope != scope}
        if any(r.run_id in other_ids for r in results):
            raise ValueError('Cross-scope competency run collision.')
        self._results = [r for r in self._results if r.scope != scope] + list(results)
        self._generation += 1

    @property
    def diagnostic(self):
        return MappingProxyType({'executed_count': len(self._results), 'passed_count': sum(r.outcome is ExecutionOutcome.PASSED for r in self._results), 'failed_count': sum(r.outcome is ExecutionOutcome.FAILED for r in self._results), 'error_count': sum(r.outcome is ExecutionOutcome.ERROR for r in self._results), 'curriculum_loaded': False, 'general_competency_claimed': False})
