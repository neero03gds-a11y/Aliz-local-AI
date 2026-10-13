"""Regression cases for checkpoint/callback invalidation found in independent review.

All data and callbacks are local fixtures. These checks demonstrate state-machine
invariants, not external NLP competency, legal approval, or provider execution.
"""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json

import pytest

from Knowledge.domain import KnowledgeDomain, KnowledgeDomainState
from Knowledge.framework import (
    AccessScope, CandidateState, KnowledgeCandidate, KnowledgeClaim,
    ResourceUse, SourceStamp,
)
from Learning.framework import (
    ExecutionOutcome, LearningState, LearningWorkflow, TeachingCandidate,
    ValidationFinding,
)
from Memory.contracts import MemoryKind
from Memory.framework import MemoryState, ScopedMemoryStore


SCOPE = AccessScope('fixture-owner', 'fixture-project')
NOW = datetime(2026, 10, 8, tzinfo=timezone.utc)
SOURCE_BYTES = b'local regression fixture'


def source_stamp(version='v1'):
    return SourceStamp(
        'fixture-source', version, sha256(SOURCE_BYTES).hexdigest(),
        'fixture-license-reference', (ResourceUse.REFERENCE, ResourceUse.TRAINING),
    )


class CallbackPolicy:
    """Runs one reentrant callback at the explicit resource-policy boundary."""

    def __init__(self):
        self.callback = None
        self.callback_count = 0

    def allows(self, source, purpose):
        if self.callback is not None:
            callback, self.callback = self.callback, None
            self.callback_count += 1
            callback()
        return True


def staged_knowledge():
    policy = CallbackPolicy()
    domain = KnowledgeDomain(resource_policy=policy)
    domain.start()
    registry = domain.registry
    stamp = source_stamp()
    registry.register_source(stamp, content=SOURCE_BYTES)
    registry.stage(KnowledgeCandidate(
        'record', 'v1', SCOPE, KnowledgeClaim('subject', 'predicate', 'value'),
        (stamp,), 'fixture-teacher',
    ))
    return domain, registry, policy


@pytest.mark.parametrize('operation', ('validate', 'review', 'restore'))
@pytest.mark.parametrize('mutation', ('revoke_source', 'stop', 'stop_and_restart'))
def test_knowledge_policy_callback_cannot_publish_stale_state(operation, mutation):
    domain, registry, policy = staged_knowledge()
    if operation in ('review', 'restore'):
        registry.validate('record', scope=SCOPE)
    if operation == 'restore':
        registry.review('record', scope=SCOPE, reviewer_id='fixture-reviewer',
                        accept=True, reason='fixture independently checked')
        checkpoint = registry.export_state(scope=SCOPE)

    if mutation == 'revoke_source':
        policy.callback = lambda: registry.revoke_source(
            'fixture-source', 'v1', reason='source withdrawn during callback')
    elif mutation == 'stop':
        policy.callback = domain.stop
    else:
        def restart():
            domain.stop()
            domain.start()
        policy.callback = restart

    with pytest.raises((ValueError, RuntimeError)):
        if operation == 'validate':
            registry.validate('record', scope=SCOPE)
        elif operation == 'review':
            registry.review('record', scope=SCOPE, reviewer_id='fixture-reviewer',
                            accept=True, reason='fixture independently checked')
        else:
            registry.restore_state(checkpoint, scope=SCOPE,
                                   expected_checksum=checkpoint['sha256'])

    assert policy.callback_count == 1
    assert registry.diagnostic['reviewed_count'] == 0
    if mutation == 'revoke_source':
        assert registry.get('record', scope=SCOPE).state is CandidateState.REVOKED
        with pytest.raises(ValueError, match='Revoked'):
            registry.register_source(source_stamp(), content=SOURCE_BYTES)
    else:
        assert registry.diagnostic['candidate_count'] == 0
        assert registry.diagnostic['source_count'] == 0
        assert domain.snapshot.state is (
            KnowledgeDomainState.STOPPED if mutation == 'stop'
            else KnowledgeDomainState.READY
        )
    domain.stop()


def test_learning_checkpoint_restore_inside_validator_invalidates_inflight_result():
    workflow = LearningWorkflow(lambda: None)
    stamp = source_stamp()
    workflow.stage(TeachingCandidate(
        'dependency', SCOPE, 's', 'p', 'value', (stamp,), 'fixture-teacher',
    ))
    workflow.stage(TeachingCandidate(
        'child', SCOPE, 's', 'p', 'value', (stamp,), 'fixture-teacher',
        ('dependency',),
    ))
    earlier = workflow.export_state(scope=SCOPE)
    finding = ValidationFinding(True, ('fixture-evidence',), 'fixture check passed')
    dependency_run = workflow.validate(
        'dependency', scope=SCOPE, validator_id='fixture-validator',
        validator=lambda candidate: finding,
    )
    assert dependency_run.outcome is ExecutionOutcome.PASSED
    workflow.review('dependency', scope=SCOPE, reviewer_id='fixture-reviewer',
                    accept=True, reason='fixture independently checked')
    callback_count = 0

    def restore_previous_state(candidate):
        nonlocal callback_count
        callback_count += 1
        workflow.restore_state(earlier, scope=SCOPE,
                               expected_checksum=earlier['sha256'])
        return finding

    with pytest.raises((ValueError, RuntimeError)):
        workflow.validate('child', scope=SCOPE, validator_id='fixture-validator',
                          validator=restore_previous_state)

    assert callback_count == 1
    assert workflow.get('dependency', scope=SCOPE).state is LearningState.STAGED
    assert workflow.get('child', scope=SCOPE).state is LearningState.STAGED
    assert workflow.validation_runs(scope=SCOPE) == ()
    with pytest.raises(ValueError):
        workflow.review('child', scope=SCOPE, reviewer_id='fixture-reviewer',
                        accept=True, reason='must not promote stale validation')


def test_corrected_then_revoked_memory_checkpoint_roundtrips_without_reactivation():
    memory = ScopedMemoryStore(lambda: None)
    original = memory.add(
        scope=SCOPE, kind=MemoryKind.EPISODIC, summary='original report',
        source_references=('original-source',), created_at=NOW, entry_id='original',
    )
    corrected = memory.correct(
        original.entry_id, scope=SCOPE, summary='corrected report',
        source_reference='correction-source', corrected_at=NOW + timedelta(seconds=1),
    )
    assert memory.revoke_dependency('original-source', scope=SCOPE) == tuple(
        sorted((original.entry_id, corrected.entry_id))
    )
    checkpoint = memory.export_state(scope=SCOPE)
    restored = ScopedMemoryStore(lambda: None)
    restored.restore_state(checkpoint, scope=SCOPE,
                           expected_checksum=checkpoint['sha256'])
    moment = NOW + timedelta(seconds=2)
    assert restored.retrieve(scope=SCOPE, now=moment) == ()
    history = restored.retrieve(scope=SCOPE, now=moment, include_history=True)
    assert len(history) == 2
    assert all(entry.state is MemoryState.REVOKED for entry in history)
    assert {entry.entry_id for entry in history} == {original.entry_id, corrected.entry_id}
    assert restored.export_state(scope=SCOPE) == checkpoint
    with pytest.raises(ValueError, match='Revoked'):
        restored.add(scope=SCOPE, kind=MemoryKind.EPISODIC, summary='new payload',
                     source_references=('original-source',), created_at=moment)


def test_source_only_revocation_survives_scope_checkpoint_and_restart():
    domain = KnowledgeDomain()
    domain.start()
    registry = domain.registry
    stamp = source_stamp()
    registry.register_source(stamp, content=SOURCE_BYTES)
    assert registry.revoke_source(stamp.source_id, stamp.version, reason='withdrawn') == ()
    checkpoint = registry.export_state(scope=SCOPE)
    assert registry.query(scope=SCOPE) == ()
    # A source-only tombstone must not need a candidate or expose source metadata.
    encoded = json.dumps(checkpoint)
    assert stamp.source_id not in encoded
    assert stamp.license_reference not in encoded
    domain.stop()
    domain.start()
    registry.restore_state(checkpoint, scope=SCOPE,
                           expected_checksum=checkpoint['sha256'])
    with pytest.raises(ValueError, match='Revoked'):
        registry.register_source(stamp, content=SOURCE_BYTES)
    # Revocation is version-specific, not a blanket ban on future versions.
    registry.register_source(source_stamp('v2'), content=SOURCE_BYTES)
    assert registry.diagnostic['source_count'] == 1
    domain.stop()
