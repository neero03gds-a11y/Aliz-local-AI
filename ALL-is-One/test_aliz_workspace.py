"""Synthetic scoped facade tests; no external resources or canonical writes."""
from datetime import datetime, timezone
from hashlib import sha256
from threading import RLock

import pytest

from Aliz.resource_policy import KnowledgeResourcePolicy
from Aliz.workspace import ScopedAlizWorkspace
from Governance.constitution import ConstitutionTrustBinding
from Governance.domain import GovernanceDomain
from Governance.resources import LicenseGrant, ResourceKey, ResourceKind, ResourceReview, ResourceSpec, ResourceUse as GovernedUse
from Knowledge.domain import KnowledgeDomain
from Knowledge.framework import AccessScope, CandidateState, KnowledgeCandidate, KnowledgeClaim, ResourceUse, SourceStamp
from Learning.domain import LearningDomain
from Learning.framework import CompetencyCase, ExecutionOutcome, LearningState, TeachingCandidate, ValidationFinding
from Memory.contracts import MemoryKind
from Memory.domain import MemoryDomain

NOW = datetime(2026, 10, 8, 12, 0, tzinfo=timezone.utc)
SCOPE = AccessScope('owner', 'project-one')
OTHER = AccessScope('owner', 'project-two')
FOREIGN = AccessScope('different-owner', 'project-one')
CONSTITUTION = b'fixture constitution'
LICENSE = b'fixture license'
RAW = {1: b'fixture data 1', 2: b'fixture data 2'}
USES = (GovernedUse.READ, GovernedUse.KNOWLEDGE_INGESTION, GovernedUse.TRAINING)
LICENSE_SPEC = ResourceSpec(ResourceKey('fixture-license', '1'), ResourceKind.LICENSE, 'fixture://license', sha256(LICENSE).hexdigest(), (GovernedUse.READ,))


def spec(version):
    return ResourceSpec(ResourceKey('fixture-data', str(version)), ResourceKind.DATA, 'fixture://data', sha256(RAW[version]).hexdigest(), USES, LICENSE_SPEC.reference)


def stamp(version):
    return SourceStamp('fixture-data', str(version), sha256(RAW[version]).hexdigest(), 'fixture-license@1', (ResourceUse.REFERENCE, ResourceUse.TRAINING))


def setup():
    governance = GovernanceDomain()
    governance.configure(binding=ConstitutionTrustBinding('binding', 'constitution', '1', sha256(CONSTITUTION).hexdigest(), 'owner', 'authority-fixture', 'review-fixture'))
    governance.start(); governance.verify_constitution(CONSTITUTION, version='1', owner_id='owner')
    knowledge = KnowledgeDomain(resource_policy=KnowledgeResourcePolicy(governance)); knowledge.start()
    memory = MemoryDomain(); memory.start(persistence_available=False)
    learning = LearningDomain(); learning.start()
    authorization = {'active': True, 'calls': 0}
    def guard():
        authorization['calls'] += 1
        if not authorization['active']: raise PermissionError('workspace authorization expired')
    lock = RLock()
    def workspace(scope=SCOPE):
        return ScopedAlizWorkspace(scope=scope, require_authorized=guard, knowledge=knowledge, memory=memory, learning=learning, governance=governance, lock=lock)
    ws = workspace()
    ws.discover_resource(LICENSE_SPEC)
    ws.stage_resource(LICENSE_SPEC.key, content=LICENSE)
    ws.validate_resource(LICENSE_SPEC.key, review=ResourceReview(LICENSE_SPEC.reference, LICENSE_SPEC.allowed_uses, 'owner', 'review', ('evidence',)))
    ws.activate_resource(LICENSE_SPEC.key)
    for version in (1, 2):
        source = spec(version)
        ws.discover_resource(source)
        ws.stage_resource(source.key, content=RAW[version])
        ws.register_license(LicenseGrant(source.reference, LICENSE_SPEC.reference, USES, 'owner', 'license-review', ('evidence',)))
        ws.validate_resource(source.key, review=ResourceReview(source.reference, USES, 'owner', 'resource-review', ('evidence',)))
        ws.activate_resource(source.key)
        ws.register_source(stamp(version), content=RAW[version])
    return ws, workspace, authorization, knowledge, memory, learning, governance


def claim(identifier, scope=SCOPE, version=1, dependencies=()):
    return KnowledgeCandidate(identifier, '1', scope, KnowledgeClaim('subject', 'predicate', f'value-{identifier}'), (stamp(version),), 'teacher', dependencies)


def lesson(identifier, scope=SCOPE, version=1, dependencies=()):
    return TeachingCandidate(identifier, scope, 'subject', 'predicate', 'fixture', (stamp(version),), 'teacher', dependencies)


def reviewed(ws, identifier, scope=SCOPE, version=1, dependencies=()):
    ws.stage_knowledge(claim(identifier, scope, version, dependencies))
    ws.validate_knowledge(identifier)
    return ws.review_knowledge(identifier, accept=True, reason='owner review')


def test_workspace_has_fixed_scope_and_no_public_services_or_owner_selector():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    reviewed(ws, 'private')
    other = workspace(OTHER)
    assert other.query_knowledge() == ()
    with pytest.raises(ValueError, match='scope'): other.stage_knowledge(claim('foreign', SCOPE))
    with pytest.raises(ValueError, match='scope'): other.stage_teaching(lesson('foreign', SCOPE))
    with pytest.raises(TypeError): ws.query_knowledge(scope=OTHER)
    assert not any(hasattr(ws, name) for name in ('knowledge', 'memory', 'learning', 'governance', 'registry', 'store', 'scope', 'owner_id'))
    auth['active'] = False
    for operation in (lambda: ws.query_knowledge(), lambda: ws.audit_knowledge(), lambda: ws.export_state('knowledge'), lambda: ws.revoke_resource(spec(1).key, reason='blocked')):
        with pytest.raises(PermissionError): operation()
    assert governance.can_use_resource(spec(1).key, GovernedUse.READ)


def test_only_reviewed_currently_eligible_records_are_returned_as_knowledge():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    ws.stage_knowledge(claim('staged'))
    assert ws.query_knowledge() == () and len(ws.audit_knowledge()) == 1
    ws.validate_knowledge('staged'); ws.review_knowledge('staged', accept=True, reason='review')
    assert ws.is_knowledge_usable('staged')
    # Simulate a global governance revocation outside this workspace.
    governance.revoke_resource(spec(1).key, reason='global source withdrawal')
    assert knowledge.registry.get('staged', scope=SCOPE).state is CandidateState.REVIEWED
    assert ws.query_knowledge() == () and not ws.is_knowledge_usable('staged')
    assert ws.audit_knowledge()[0].state is CandidateState.REVIEWED


def test_exact_version_resource_revocation_propagates_only_within_fixed_scope():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    reviewed(ws, 'k-v1')
    reviewed(ws, 'k-dependent', dependencies=('k-v1',))
    reviewed(ws, 'k-v2', version=2)
    other = workspace(OTHER)
    reviewed(other, 'other-k', OTHER)
    m1 = ws.add_memory(kind=MemoryKind.SEMANTIC, summary='source one', source_references=('fixture-data@1',), created_at=NOW)
    m2 = ws.add_memory(kind=MemoryKind.SEMANTIC, summary='source two', source_references=('fixture-data@2',), created_at=NOW)
    mk = ws.add_memory(kind=MemoryKind.SEMANTIC, summary='claim dependency', source_references=('k-dependent',), created_at=NOW)
    other_memory = other.add_memory(kind=MemoryKind.SEMANTIC, summary='other scope source', source_references=('fixture-data@1',), created_at=NOW)
    ws.stage_teaching(lesson('learn-v1'))
    ws.stage_teaching(lesson('learn-v2', version=2))
    ws.stage_teaching(lesson('learn-dependent', version=2, dependencies=('learn-v1',)))
    other.stage_teaching(lesson('other-learning', OTHER))
    result = ws.revoke_resource(spec(1).key, reason='withdrawn exact version')
    assert result.resources == (spec(1).key,)
    assert set(result.knowledge_ids) == {'k-v1', 'k-dependent'}
    assert set(result.memory_ids) == {m1.entry_id, mk.entry_id}
    assert set(result.learning_ids) == {'learn-v1', 'learn-dependent'}
    assert [x.record_id for x in ws.query_knowledge()] == ['k-v2']
    assert ws.retrieve_memory(now=NOW) == (m2,)
    assert learning.workflow.get('learn-v2', scope=SCOPE).state is LearningState.STAGED
    # Global eligibility affects other-scope reads without deleting their audit records.
    assert knowledge.registry.get('other-k', scope=OTHER).state is CandidateState.REVIEWED
    assert learning.workflow.get('other-learning', scope=OTHER).state is LearningState.STAGED
    assert other_memory in memory.store.retrieve(scope=OTHER, now=NOW)
    assert other.query_knowledge() == () and other.retrieve_memory(now=NOW) == ()
    with pytest.raises(ValueError): other.add_memory(kind=MemoryKind.SEMANTIC, summary='again', source_references=('fixture-data@1',), created_at=NOW)


def test_license_artifact_revocation_invalidates_all_dependent_versions():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    reviewed(ws, 'one', version=1); reviewed(ws, 'two', version=2)
    ws.stage_teaching(lesson('learning', version=2))
    ws.add_memory(kind=MemoryKind.SEMANTIC, summary='memory', source_references=('fixture-data@2',), created_at=NOW)
    result = ws.revoke_resource(LICENSE_SPEC.key, reason='license artifact withdrawn')
    assert set(result.resources) == {LICENSE_SPEC.key, spec(1).key, spec(2).key}
    assert set(result.knowledge_ids) == {'one', 'two'}
    assert result.learning_ids == ('learning',)
    assert len(result.memory_ids) == 1
    assert ws.query_knowledge() == ()
    # Repeated revocation also performs fixed-scope cleanup deterministically.
    assert ws.revoke_resource(LICENSE_SPEC.key, reason='again').resources == result.resources


def test_license_grant_revocation_is_version_specific_and_reviews_require_owner():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    reviewed(ws, 'one', version=1); reviewed(ws, 'two', version=2)
    with pytest.raises(ValueError, match='owner'):
        ws.register_license(LicenseGrant(spec(1).reference, LICENSE_SPEC.reference, USES, 'other-reviewer', 'review', ('evidence',)))
    with pytest.raises(ValueError, match='owner'):
        ws.validate_resource(spec(1).key, review=ResourceReview(spec(1).reference, USES, 'other-reviewer', 'review', ('evidence',)))
    result = ws.revoke_license(spec(1).key, reason='grant withdrawn')
    assert result.resources == (spec(1).key,)
    assert [c.record_id for c in ws.query_knowledge()] == ['two']


def test_workspace_checkpoint_roundtrip_rejects_scope_tampering_and_stale_resources():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    reviewed(ws, 'one')
    ws.add_memory(kind=MemoryKind.PROJECT, summary='fixture', source_references=('fixture-data@1',), created_at=NOW)
    ws.stage_teaching(lesson('teaching'))
    ws.validate_teaching('teaching', validator_id='validator', validator=lambda _: ValidationFinding(True, ('independent',), 'fixture'))
    ws.review_teaching('teaching', accept=True, reason='review')
    for domain in ('knowledge', 'memory', 'learning'):
        state = ws.export_state(domain)
        ws.restore_state(domain, state, expected_checksum=state['sha256'])
        with pytest.raises(ValueError): workspace(OTHER).restore_state(domain, state, expected_checksum=state['sha256'])
    memory_state, learning_state = ws.export_state('memory'), ws.export_state('learning')
    governance.revoke_resource(spec(1).key, reason='global withdrawal')
    with pytest.raises(ValueError, match='ineligible'): ws.restore_state('memory', memory_state, expected_checksum=memory_state['sha256'])
    with pytest.raises(ValueError, match='ineligible'): ws.restore_state('learning', learning_state, expected_checksum=learning_state['sha256'])
    with pytest.raises(ValueError): ws.export_state('governance')


def test_teaching_and_competency_wrappers_record_actual_results_under_scope():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    ws.stage_teaching(lesson('teaching'))
    calls = []
    def validator(candidate): calls.append(candidate.candidate_id); return ValidationFinding(True, ('evidence',), 'checked')
    assert ws.validate_teaching('teaching', validator_id='validator', validator=validator).outcome is ExecutionOutcome.PASSED
    assert calls == ['teaching']
    assert ws.review_teaching('teaching', accept=True, reason='review').reviewed_by == 'owner'
    assert workspace(OTHER).audit_teaching() == ()
    case = CompetencyCase('case', 'echo', 'x', 'y', 'oracle')
    result = ws.run_competency(case, backend_reference='fixture', execute=lambda _: 'not-y')
    assert result.outcome is ExecutionOutcome.FAILED
    assert ws.competency_results() == (result,) and workspace(OTHER).competency_results() == ()
    state = ws.export_state('competencies'); ws.restore_state('competencies', state, expected_checksum=state['sha256'])
    governance.revoke_resource(spec(1).key, reason='withdrawal')
    with pytest.raises(ValueError): ws.validate_teaching('teaching', validator_id='validator', validator=validator)


def test_memory_consolidation_correction_forgetting_and_foreign_id_denial():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    a = ws.add_memory(kind=MemoryKind.PERSONAL, summary='a', source_references=('turn-a',), created_at=NOW)
    b = ws.add_memory(kind=MemoryKind.PERSONAL, summary='b', source_references=('turn-b',), created_at=NOW)
    result = ws.consolidate_memory((a.entry_id, b.entry_id), summary='combined', created_at=NOW)
    assert result.dependencies == (a.entry_id, b.entry_id)
    other = workspace(OTHER)
    with pytest.raises(KeyError): other.forget_memory(a.entry_id)
    with pytest.raises(KeyError): other.correct_memory(a.entry_id, summary='x', source_reference='x', corrected_at=NOW)
    corrected = ws.correct_memory(a.entry_id, summary='corrected', source_reference='correction', corrected_at=NOW)
    assert corrected.supersedes == a.entry_id
    forgotten = ws.forget_memory(a.entry_id)
    assert corrected.entry_id in forgotten and result.entry_id in forgotten


def test_workspace_rechecks_sources_even_if_domain_lacks_resource_bridge():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    standalone = KnowledgeDomain(); standalone.start()
    isolated = ScopedAlizWorkspace(scope=SCOPE, require_authorized=lambda: None, knowledge=standalone, memory=memory, learning=learning, governance=governance)
    isolated.register_source(stamp(1), content=RAW[1])
    reviewed(isolated, 'known')
    state = isolated.export_state('knowledge')
    governance.revoke_resource(spec(1).key, reason='resource withdrawn')
    assert isolated.query_knowledge() == ()
    with pytest.raises(ValueError, match='ineligible'): isolated.restore_state('knowledge', state, expected_checksum=state['sha256'])
    isolated.stage_knowledge(claim('new'))
    with pytest.raises(ValueError, match='eligible'): isolated.validate_knowledge('new')


def test_workspace_checks_authorization_inside_supplied_lock():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    lock = RLock()
    checks = []
    def require():
        # CPython RLock exposes ownership for this lock/guard contract test.
        checks.append(lock._is_owned())
    fixed = ScopedAlizWorkspace(scope=SCOPE, require_authorized=require, knowledge=knowledge, memory=memory, learning=learning, governance=governance, lock=lock)
    fixed.query_knowledge(); fixed.export_state('memory')
    assert checks == [True, True, True, True]


def test_memory_indirect_learning_reference_rechecks_global_resource_eligibility():
    ws, workspace, auth, knowledge, memory, learning, governance = setup()
    other = workspace(OTHER)
    other.stage_teaching(lesson('learned-reference', OTHER))
    other.validate_teaching('learned-reference', validator_id='validator', validator=lambda _: ValidationFinding(True, ('evidence',), 'fixture'))
    other.review_teaching('learned-reference', accept=True, reason='review')
    other.add_memory(kind=MemoryKind.SEMANTIC, summary='derived from reviewed learning', source_references=('learned-reference',), created_at=NOW)
    assert len(other.retrieve_memory(now=NOW)) == 1
    ws.revoke_resource(spec(1).key, reason='withdrawn in another project')
    assert learning.workflow.get('learned-reference', scope=OTHER).state is LearningState.REVIEWED
    assert other.retrieve_memory(now=NOW) == ()
