"""Synthetic fixture verification; no foundation data or models are loaded."""
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json

import pytest

from Knowledge.domain import KnowledgeDomain
from Knowledge.framework import (
    AccessScope, CandidateState, Concept, KnowledgeCandidate, KnowledgeClaim,
    Lexeme, RelationKind, ResourceUse, SemanticRelation, Sense, SourceStamp,
)
from Knowledge.state import envelope
from Learning.domain import LearningDomain
from Learning.framework import (
    CompetencyCase, ExecutionOutcome, LearningState, TeachingCandidate,
    TeachingRequest, ValidationFinding,
)
from Memory.contracts import MemoryKind
from Memory.domain import MemoryDomain
from Memory.framework import MemoryEvidence, MemoryState

NOW = datetime(2026, 10, 8, 10, 0, tzinfo=timezone.utc)
SCOPE = AccessScope('owner-a', 'project-a')
OTHER = AccessScope('owner-b', 'project-a')
OTHER_PROJECT = AccessScope('owner-a', 'project-b')
RAW = b'synthetic fixture only'
SOURCE = SourceStamp('fixture', 'v1', sha256(RAW).hexdigest(), 'test-only-license', (ResourceUse.REFERENCE, ResourceUse.TRAINING, ResourceUse.EVALUATION))


def knowledge():
    domain = KnowledgeDomain()
    domain.start()
    domain.registry.register_source(SOURCE, content=RAW)
    return domain


def candidate(identifier='claim', payload=None, scope=SCOPE, dependencies=()):
    return KnowledgeCandidate(identifier, '1', scope, payload or KnowledgeClaim('fixture.subject', 'fixture.predicate', 'fixture.value'), (SOURCE,), 'teacher', dependencies)


def reviewed(registry, record):
    registry.stage(record)
    checked = registry.validate(record.record_id, scope=record.scope)
    assert checked.state is CandidateState.VALIDATED
    return registry.review(record.record_id, scope=record.scope, reviewer_id='reviewer', accept=True, reason='fixture inspection')


def memory():
    domain = MemoryDomain()
    domain.start(persistence_available=False)
    return domain


def lesson(identifier='lesson', scope=SCOPE, deps=()):
    return TeachingCandidate(identifier, scope, 'subject', 'predicate', 'value', (SOURCE,), 'teacher', deps)


def good_validation(_):
    return ValidationFinding(True, ('independent-fixture-evidence',), 'actual fixture validation')


def roundtrip(value):
    return json.loads(json.dumps(value))


class MemoryPort:
    def __init__(self): self.values = {}
    def save(self, key, state): self.values[key] = roundtrip(state)
    def load(self, key): return self.values[key]


def test_sources_hash_version_and_license_validation_are_real():
    domain = KnowledgeDomain()
    with pytest.raises(RuntimeError): domain.registry.register_source(SOURCE, content=RAW)
    domain.start()
    with pytest.raises(ValueError, match='hash mismatch'): domain.registry.register_source(SOURCE, content=b'wrong')
    domain.registry.register_source(SOURCE, content=RAW)
    with pytest.raises(ValueError, match='immutable'):
        domain.registry.register_source(replace(SOURCE, license_reference='changed'), content=RAW)
    domain.registry.stage(candidate())
    blocked = domain.registry.validate('claim', scope=SCOPE, purpose=ResourceUse.DISTRIBUTION)
    assert blocked.state is CandidateState.STAGED
    assert 'resource_use_not_allowed' in blocked.validation_errors
    with pytest.raises(ValueError): domain.registry.review('claim', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='x')
    assert domain.registry.validate('claim', scope=SCOPE).state is CandidateState.VALIDATED
    with pytest.raises(ValueError): domain.registry.review('claim', scope=SCOPE, reviewer_id='teacher', accept=True, reason='x')
    result = domain.registry.review('claim', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='fixture')
    assert result.state is CandidateState.REVIEWED and result.canonical is False
    assert domain.registry.get('claim', scope=OTHER) is None
    assert domain.registry.query(scope=OTHER_PROJECT) == ()


def test_lexeme_sense_concept_and_relation_dependencies_are_typed_and_revocable():
    registry = knowledge().registry
    reviewed(registry, candidate('concept', Concept('fixture.dog', 'synthetic definition', 'fixture')))
    reviewed(registry, candidate('lexeme', Lexeme('hu', 'kutya', 'NOUN')))
    reviewed(registry, candidate('sense', Sense('lexeme', 'concept', 'fixture sense', 'general')))
    reviewed(registry, candidate('concept2', Concept('fixture.animal', 'second synthetic definition', 'fixture')))
    reviewed(registry, candidate('relation', SemanticRelation('concept', 'concept2', RelationKind.NARROWER, 'general')))
    registry.stage(candidate('bad', Sense('concept', 'lexeme', 'wrong types', 'general')))
    assert 'invalid_sense_target_type' in registry.validate('bad', scope=SCOPE).validation_errors
    changed = registry.revoke('concept', scope=SCOPE, reason='source correction')
    assert {'concept', 'sense', 'relation'} <= set(changed)
    assert registry.get('lexeme', scope=SCOPE).state is CandidateState.REVIEWED
    with pytest.raises(ValueError): registry.review('sense', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='x')


def test_cross_scope_dependency_cannot_validate_or_reveal_content():
    registry = knowledge().registry
    reviewed(registry, candidate('private', scope=OTHER))
    registry.stage(candidate('dependent', dependencies=('private',)))
    assert registry.validate('dependent', scope=SCOPE).validation_errors == ('dependency_not_reviewed_or_accessible',)
    with pytest.raises(KeyError): registry.revoke('private', scope=SCOPE, reason='x')


def test_curriculum_is_structural_and_lifecycle_clears_candidates():
    domain = knowledge()
    assert [x.block_id for x in domain.curriculum.blocks] == [f'{i:02}' for i in range(19)]
    assert all(x.loaded is False and isinstance(x.title, str) and x.title for x in domain.curriculum.blocks)
    assert domain.curriculum.blocks[0].title == 'ÖNAZONOSSÁG ÉS MŰKÖDÉSI ALAPOK'
    reviewed(domain.registry, candidate())
    assert domain.snapshot.framework['registry']['reviewed_count'] == 1
    assert 'fixture.value' not in repr(domain.snapshot.diagnostic())
    domain.stop()
    with pytest.raises(RuntimeError): domain.registry.query(scope=SCOPE)
    domain.start()
    assert domain.registry.query(scope=SCOPE) == ()


def test_knowledge_checkpoint_scope_digest_schema_and_atomic_restore():
    source = knowledge()
    reviewed(source.registry, candidate())
    state = roundtrip(source.registry.export_state(scope=SCOPE))
    target = knowledge()
    target.registry.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])
    assert target.registry.get('claim', scope=SCOPE).state is CandidateState.REVIEWED
    before = target.registry.export_state(scope=SCOPE)
    broken = roundtrip(state)
    broken['payload']['records']['$tuple'][0]['fields']['scope']['fields']['owner_id'] = 'other-owner'
    with pytest.raises(ValueError): target.registry.restore_state(broken, scope=SCOPE, expected_checksum=state['sha256'])
    with pytest.raises(ValueError): target.registry.restore_state(state, scope=OTHER, expected_checksum=state['sha256'])
    assert target.registry.export_state(scope=SCOPE) == before
    target.registry.revoke_source('fixture', 'v1', reason='withdrawn')
    with pytest.raises(ValueError): target.registry.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])


def test_knowledge_restore_rejects_rehashed_forged_review_and_cycles():
    domain = knowledge()
    invalid = replace(candidate(), state=CandidateState.REVIEWED)
    state = envelope('knowledge', SCOPE, {'records': (invalid,), 'sources': (SOURCE,), 'revoked_sources': (), 'revoked_fingerprints': ()})
    with pytest.raises(ValueError): domain.registry.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])
    a, b = candidate('a', dependencies=('b',)), candidate('b', dependencies=('a',))
    state = envelope('knowledge', SCOPE, {'records': (a, b), 'sources': (SOURCE,), 'revoked_sources': (), 'revoked_fingerprints': ()})
    with pytest.raises(ValueError, match='Cyclic'): domain.registry.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])
    assert domain.registry.query(scope=SCOPE) == ()


def test_memory_scope_expiry_and_bounded_retrieval():
    store = memory().store
    a = store.add(scope=SCOPE, kind=MemoryKind.PERSONAL, summary='private preference', source_references=('input-a',), created_at=NOW, expires_at=NOW+timedelta(hours=1))
    store.add(scope=OTHER_PROJECT, kind=MemoryKind.PROJECT, summary='other project', source_references=('input-b',), created_at=NOW)
    assert store.retrieve(scope=OTHER, now=NOW) == ()
    assert store.retrieve(scope=SCOPE, now=NOW, query='PREFERENCE') == (a,)
    assert store.retrieve(scope=SCOPE, now=NOW+timedelta(hours=1)) == ()
    assert store.retrieve(scope=SCOPE, now=NOW-timedelta(seconds=1)) == ()
    with pytest.raises(ValueError): store.retrieve(scope=SCOPE, limit=101)
    with pytest.raises(KeyError): store.forget(a.entry_id, scope=OTHER)


def test_memory_correction_invalidates_consolidation_and_forgetting_removes_payload():
    store = memory().store
    a = store.add(scope=SCOPE, kind=MemoryKind.PERSONAL, summary='secret 10', source_references=('input-a',), created_at=NOW)
    b = store.add(scope=SCOPE, kind=MemoryKind.PERSONAL, summary='secret b', source_references=('input-b',), created_at=NOW)
    derived = store.consolidate((a.entry_id, b.entry_id), scope=SCOPE, summary='secret derived', created_at=NOW)
    assert derived.evidence is MemoryEvidence.DERIVED and not derived.canonical
    corrected = store.correct(a.entry_id, scope=SCOPE, summary='secret 11', source_reference='correction', corrected_at=NOW+timedelta(seconds=1))
    history = store.retrieve(scope=SCOPE, now=NOW+timedelta(seconds=2), include_history=True)
    assert next(x for x in history if x.entry_id == a.entry_id).state is MemoryState.SUPERSEDED
    assert next(x for x in history if x.entry_id == derived.entry_id).state is MemoryState.REVOKED
    assert corrected.revision == 2 and corrected.supersedes == a.entry_id
    forgotten = store.forget(a.entry_id, scope=SCOPE)
    assert corrected.entry_id in forgotten and derived.entry_id in forgotten
    state = store.export_state(scope=SCOPE)
    assert 'secret 10' not in json.dumps(state) and 'secret 11' not in json.dumps(state)


def test_memory_checkpoint_port_roundtrip_and_monotonic_forgetting():
    domain = memory()
    entry = domain.store.add(scope=SCOPE, kind=MemoryKind.PROJECT, summary='fixture', source_references=('source',), created_at=NOW)
    port = MemoryPort()
    digest = domain.store.checkpoint(port, 'checkpoint', scope=SCOPE)
    target = memory()
    target.store.restore_checkpoint(port, 'checkpoint', scope=SCOPE, expected_checksum=digest)
    assert target.store.retrieve(scope=SCOPE, now=NOW) == (entry,)
    target.store.forget(entry.entry_id, scope=SCOPE)
    with pytest.raises(ValueError, match='forgotten'): target.store.restore_checkpoint(port, 'checkpoint', scope=SCOPE, expected_checksum=digest)
    domain.stop()
    with pytest.raises(RuntimeError): domain.store.retrieve(scope=SCOPE)
    domain.start(persistence_available=False)
    assert domain.store.retrieve(scope=SCOPE, now=NOW) == ()


def test_teacher_validator_review_are_executed_not_assumed_passed():
    domain = LearningDomain(); domain.start()
    calls = []
    request = TeachingRequest('request', SCOPE, 'fixture', 'question')
    def teacher(req):
        calls.append(req.request_id)
        return lesson()
    result = domain.workflow.teach(request, teacher_id='teacher', teacher=teacher)
    assert calls == ['request'] and result.candidate_id == 'lesson'
    with pytest.raises(ValueError): domain.workflow.review('lesson', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='premature')
    failed = domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=lambda c: ValidationFinding(False, ('counterexample',), 'failed fixture'))
    assert failed.outcome is ExecutionOutcome.FAILED
    assert domain.workflow.get('lesson', scope=SCOPE).state is LearningState.STAGED
    passed = domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=good_validation)
    assert passed.outcome is ExecutionOutcome.PASSED
    accepted = domain.workflow.review('lesson', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='reviewed fixture')
    assert accepted.state is LearningState.REVIEWED and not accepted.canonical
    assert domain.workflow.get('lesson', scope=OTHER) is None


def test_learning_errors_license_blocks_and_revocation_remain_explicit():
    domain = LearningDomain(); domain.start()
    def broken(_): raise RuntimeError('sensitive error text')
    run = domain.workflow.teach(TeachingRequest('x', SCOPE, 't', 'q'), teacher_id='teacher', teacher=broken)
    assert run.candidate_id is None and run.error_type == 'RuntimeError'
    domain.workflow.stage(lesson())
    run = domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=broken)
    assert run.outcome is ExecutionOutcome.ERROR and run.finding is None
    domain.workflow.stage(lesson('dependent', deps=('lesson',)))
    assert set(domain.workflow.revoke_dependency('fixture', scope=SCOPE)) == {'lesson', 'dependent'}
    with pytest.raises(ValueError): domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=good_validation)
    restricted = replace(lesson('restricted'), sources=(replace(SOURCE, source_id='restricted-source', allowed_uses=(ResourceUse.REFERENCE,)),))
    domain.workflow.stage(restricted)
    called = []
    run = domain.workflow.validate('restricted', scope=SCOPE, validator_id='validator', validator=lambda c: called.append(c))
    assert not called and run.outcome is ExecutionOutcome.FAILED


def test_learning_checkpoint_retains_executed_evidence_and_blocks_forgery():
    domain = LearningDomain(); domain.start()
    domain.workflow.stage(lesson())
    domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=good_validation)
    domain.workflow.review('lesson', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='fixture')
    state = roundtrip(domain.workflow.export_state(scope=SCOPE))
    target = LearningDomain(); target.start()
    target.workflow.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])
    assert target.workflow.get('lesson', scope=SCOPE).state is LearningState.REVIEWED
    forged = envelope('learning', SCOPE, {'candidates': (replace(lesson(), state=LearningState.REVIEWED, reviewed_by='r', review_reason='fake'),), 'validations': (), 'teacher_runs': (), 'revoked': ()})
    with pytest.raises(ValueError): target.workflow.restore_state(forged, scope=SCOPE, expected_checksum=forged['sha256'])
    assert target.workflow.get('lesson', scope=SCOPE).state is LearningState.REVIEWED
    target.workflow.revoke_dependency('fixture', scope=SCOPE)
    with pytest.raises(ValueError): target.workflow.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])


def test_competency_runner_records_actual_pass_fail_error_and_portable_results():
    domain = LearningDomain(); domain.start()
    case = CompetencyCase('case', 'synthetic.echo', 'input', 'expected', 'reviewed-fixture-oracle', True)
    calls = []
    def correct(value): calls.append(value); return 'expected'
    passed = domain.competencies.run(case, scope=SCOPE, backend_reference='fixture-v1', execute=correct)
    failed = domain.competencies.run(case, scope=SCOPE, backend_reference='fixture-v1', execute=lambda x: 'wrong')
    def broken(_): raise RuntimeError('not a pass')
    error = domain.competencies.run(case, scope=SCOPE, backend_reference='fixture-v1', execute=broken)
    assert calls == ['input']
    assert passed.outcome is ExecutionOutcome.PASSED
    assert failed.outcome is ExecutionOutcome.FAILED and failed.actual_output == 'wrong'
    assert error.outcome is ExecutionOutcome.ERROR and error.actual_output is None
    assert domain.competencies.results(scope=OTHER) == ()
    state = roundtrip(domain.competencies.export_state(scope=SCOPE))
    target = LearningDomain(); target.start()
    target.competencies.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])
    assert target.competencies.results(scope=SCOPE) == (passed, failed, error)
    assert target.snapshot.framework['competencies']['general_competency_claimed'] is False
    target.stop(); target.start()
    assert target.competencies.results(scope=SCOPE) == ()


def test_resource_policy_denial_and_exception_are_fail_closed():
    class Policy:
        def __init__(self): self.calls = []; self.fail = False
        def allows(self, source, purpose):
            self.calls.append((source, purpose))
            if self.fail: raise RuntimeError('unavailable policy')
            return False
    policy = Policy()
    domain = KnowledgeDomain(resource_policy=policy); domain.start()
    domain.registry.register_source(SOURCE, content=RAW)
    domain.registry.stage(candidate())
    result = domain.registry.validate('claim', scope=SCOPE)
    assert result.state is CandidateState.STAGED and 'resource_policy_denied' in result.validation_errors
    assert policy.calls == [(SOURCE, ResourceUse.REFERENCE)]
    policy.fail = True
    assert domain.registry.validate('claim', scope=SCOPE).state is CandidateState.STAGED


def test_registry_checkpoint_preserves_validation_purpose_and_source_revocation():
    domain = knowledge()
    domain.registry.stage(candidate())
    domain.registry.validate('claim', scope=SCOPE, purpose=ResourceUse.TRAINING)
    domain.registry.review('claim', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='fixture')
    port = MemoryPort()
    digest = domain.registry.checkpoint(port, 'k', scope=SCOPE)
    target = KnowledgeDomain(); target.start()
    target.registry.restore_checkpoint(port, 'k', scope=SCOPE, expected_checksum=digest)
    assert target.registry.get('claim', scope=SCOPE).validation_purpose is ResourceUse.TRAINING
    target.registry.revoke_source('fixture', 'v1', reason='withdrawn')
    state = target.registry.export_state(scope=SCOPE)
    target.stop(); target.start()
    target.registry.restore_state(roundtrip(state), scope=SCOPE, expected_checksum=state['sha256'])
    assert target.registry.get('claim', scope=SCOPE).state is CandidateState.REVOKED
    with pytest.raises(ValueError): target.registry.register_source(SOURCE, content=RAW)


def test_memory_restore_is_atomic_for_invalid_schema_scope_and_cycle():
    store = memory().store
    a = store.add(scope=SCOPE, kind=MemoryKind.PROJECT, summary='a', source_references=('a-source',), created_at=NOW)
    b = store.add(scope=SCOPE, kind=MemoryKind.PROJECT, summary='b', source_references=('b-source',), created_at=NOW)
    before = store.export_state(scope=SCOPE)
    cycle = envelope('memory', SCOPE, {'entries': (replace(a, dependencies=(b.entry_id,)), replace(b, dependencies=(a.entry_id,))), 'forgotten': (), 'revoked': ()})
    with pytest.raises(ValueError, match='Cyclic'): store.restore_state(cycle, scope=SCOPE, expected_checksum=cycle['sha256'])
    wrong_scope = envelope('memory', SCOPE, {'entries': (replace(a, scope=OTHER),), 'forgotten': (), 'revoked': ()})
    with pytest.raises(ValueError): store.restore_state(wrong_scope, scope=SCOPE, expected_checksum=wrong_scope['sha256'])
    corrupt = roundtrip(before); corrupt['schema_version'] = 99
    with pytest.raises(ValueError): store.restore_state(corrupt, scope=SCOPE, expected_checksum=before['sha256'])
    assert store.export_state(scope=SCOPE) == before


def test_memory_revoked_source_cannot_return_through_add_or_checkpoint():
    store = memory().store
    store.add(scope=SCOPE, kind=MemoryKind.PERSONAL, summary='withdrawn', source_references=('source',), created_at=NOW)
    before = store.export_state(scope=SCOPE)
    store.revoke_dependency('source', scope=SCOPE)
    assert store.retrieve(scope=SCOPE, now=NOW) == ()
    with pytest.raises(ValueError): store.add(scope=SCOPE, kind=MemoryKind.PERSONAL, summary='again', source_references=('source',), created_at=NOW)
    with pytest.raises(ValueError): store.restore_state(before, scope=SCOPE, expected_checksum=before['sha256'])
    state = store.export_state(scope=SCOPE)
    fresh = memory().store
    fresh.restore_state(roundtrip(state), scope=SCOPE, expected_checksum=state['sha256'])
    assert fresh.retrieve(scope=SCOPE, now=NOW) == ()
    with pytest.raises(ValueError): fresh.add(scope=SCOPE, kind=MemoryKind.PERSONAL, summary='again', source_references=('source',), created_at=NOW)


def test_learning_dependencies_must_be_reviewed_and_scope_local():
    domain = LearningDomain(); domain.start()
    domain.workflow.stage(lesson())
    domain.workflow.stage(lesson('derived', deps=('lesson',)))
    called = []
    failed = domain.workflow.validate('derived', scope=SCOPE, validator_id='validator', validator=lambda c: called.append(c))
    assert failed.outcome is ExecutionOutcome.FAILED and not called
    domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=good_validation)
    domain.workflow.review('lesson', scope=SCOPE, reviewer_id='reviewer', accept=True, reason='fixture')
    assert domain.workflow.validate('derived', scope=SCOPE, validator_id='validator', validator=good_validation).outcome is ExecutionOutcome.PASSED
    domain.workflow.stage(lesson('cross-scope', scope=OTHER, deps=('lesson',)))
    assert domain.workflow.validate('cross-scope', scope=OTHER, validator_id='validator', validator=good_validation).outcome is ExecutionOutcome.FAILED
    domain.workflow.revoke_dependency('lesson', scope=SCOPE)
    assert domain.workflow.get('derived', scope=SCOPE).state is LearningState.REVOKED


def test_learning_restore_checks_missing_executed_evidence_atomically():
    domain = LearningDomain(); domain.start()
    domain.workflow.stage(lesson())
    before = domain.workflow.export_state(scope=SCOPE)
    invalid = replace(lesson('fake'), state=LearningState.VALIDATED)
    forged = envelope('learning', SCOPE, {'candidates': (invalid,), 'validations': (), 'teacher_runs': (), 'revoked': ()})
    with pytest.raises(ValueError): domain.workflow.restore_state(forged, scope=SCOPE, expected_checksum=forged['sha256'])
    assert domain.workflow.export_state(scope=SCOPE) == before
    port = MemoryPort(); digest = domain.workflow.checkpoint(port, 'learning', scope=SCOPE)
    fresh = LearningDomain(); fresh.start()
    fresh.workflow.restore_checkpoint(port, 'learning', scope=SCOPE, expected_checksum=digest)
    assert fresh.workflow.get('lesson', scope=SCOPE).state is LearningState.STAGED


def test_teacher_and_competency_cannot_commit_results_across_restart():
    domain = LearningDomain(); domain.start()
    def teacher(_):
        domain.stop(); domain.start()
        return lesson()
    with pytest.raises(RuntimeError, match='session changed'):
        domain.workflow.teach(TeachingRequest('req', SCOPE, 'topic', 'question'), teacher_id='teacher', teacher=teacher)
    assert domain.workflow.queue(scope=SCOPE) == ()
    case = CompetencyCase('c', 'echo', 'x', 'y', 'oracle')
    def execute(_):
        domain.stop(); domain.start()
        return 'y'
    with pytest.raises(RuntimeError, match='session changed'):
        domain.competencies.run(case, scope=SCOPE, backend_reference='fixture', execute=execute)
    assert domain.competencies.results(scope=SCOPE) == ()


def test_competency_import_rejects_fabricated_pass_even_with_new_checksum():
    domain = LearningDomain(); domain.start()
    case = CompetencyCase('c', 'echo', 'x', 'expected', 'oracle')
    domain.competencies.run(case, scope=SCOPE, backend_reference='fixture', execute=lambda _: 'wrong')
    state = domain.competencies.export_state(scope=SCOPE)
    raw = roundtrip(state)
    raw['payload']['results']['$tuple'][0]['fields']['outcome']['value'] = 'passed'
    # Attacker can recompute a checksum, but record validation still rejects an inconsistent result.
    from hashlib import sha256
    body = {k: raw[k] for k in ('schema_version', 'domain', 'scope', 'payload')}
    raw['sha256'] = sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()
    with pytest.raises(ValueError, match='contradicts'):
        domain.competencies.restore_state(raw, scope=SCOPE, expected_checksum=raw['sha256'])
    assert domain.competencies.results(scope=SCOPE)[0].outcome is ExecutionOutcome.FAILED


def test_validation_history_survives_json_roundtrip_and_diagnostics_are_serializable():
    domain = LearningDomain(); domain.start()
    domain.workflow.stage(lesson())
    domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=lambda _: ValidationFinding(False, ('counterexample',), 'first run fails'))
    domain.workflow.validate('lesson', scope=SCOPE, validator_id='validator', validator=good_validation)
    assert [r.outcome for r in domain.workflow.validation_runs(scope=SCOPE)] == [ExecutionOutcome.FAILED, ExecutionOutcome.PASSED]
    assert domain.snapshot.framework['workflow']['validation_execution_count'] == 2
    state = roundtrip(domain.workflow.export_state(scope=SCOPE))
    target = LearningDomain(); target.start()
    target.workflow.restore_state(state, scope=SCOPE, expected_checksum=state['sha256'])
    assert target.workflow.validation_runs(scope=SCOPE) == domain.workflow.validation_runs(scope=SCOPE)
    for instance in (domain, knowledge(), memory()):
        assert json.loads(json.dumps(dict(instance.snapshot.diagnostic())))['state'] == 'ready'
