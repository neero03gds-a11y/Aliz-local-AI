"""Deferred local watchdog checks. Only temporary files and our stdlib child.

These checks must be explicitly run later; importing the module starts nothing.
"""
from dataclasses import replace
from hashlib import sha256
import os
import signal
from time import monotonic, sleep

import pytest

from Security.GuardDog import GuardDog
from test_aliz_interpretation_bridge import deny_network  # autouse socket blocker


def pinned(tmp_path):
    path = tmp_path / 'pinned.txt'
    path.write_bytes(b'explicit fixture bytes')
    return path, {str(path): sha256(path.read_bytes()).hexdigest()}


def await_restriction(guard):
    deadline = monotonic() + 3
    while monotonic() < deadline:
        snapshot = guard.poll()
        if snapshot.restricted:
            return snapshot
        sleep(0.02)
    raise AssertionError('Guard did not report the injected fault.')


def test_child_lifecycle_and_payload_free_diagnostics(tmp_path):
    path, pins = pinned(tmp_path)
    guard = GuardDog(pins)
    try:
        snapshot = guard.start()
        assert snapshot.running and not snapshot.restricted
        assert guard._process.pid != os.getpid()
        assert str(path) not in str(snapshot.diagnostic())
        assert b'explicit fixture bytes'.decode() not in str(snapshot.diagnostic())
    finally:
        stopped = guard.stop()
    assert not stopped.running and stopped.state == 'stopped'
    assert not stopped.recovery_required


@pytest.mark.parametrize('fault', ['changed', 'missing', 'symlink'])
def test_file_fault_latches_even_after_restoration_and_restart(tmp_path, fault):
    path, pins = pinned(tmp_path)
    original = path.read_bytes()
    guard = GuardDog(pins, interval_seconds=0.1)
    try:
        assert not guard.start().restricted
        if fault == 'changed':
            path.write_bytes(b'changed')
        elif fault == 'missing':
            path.unlink()
        else:
            other = tmp_path / 'other.txt'
            other.write_bytes(original)
            path.unlink()
            path.symlink_to(other)
        assert await_restriction(guard).recovery_required
        if path.is_symlink():
            path.unlink()
        path.write_bytes(original)
        guard.stop()
        assert guard.start().restricted
        assert not guard.poll().running
    finally:
        guard.stop()


def test_worker_death_restricts_without_restarting(tmp_path):
    _, pins = pinned(tmp_path)
    guard = GuardDog(pins)
    try:
        assert not guard.start().restricted
        guard._process.kill()
        assert await_restriction(guard).recovery_required
    finally:
        guard.stop()


def test_stalled_worker_heartbeat_restricts(tmp_path):
    _, pins = pinned(tmp_path)
    guard = GuardDog(pins, interval_seconds=0.1, heartbeat_timeout_seconds=0.3)
    try:
        assert not guard.start().restricted
        os.kill(guard._process.pid, signal.SIGSTOP)
        assert await_restriction(guard).recovery_required
    finally:
        if guard._process is not None and guard._process.poll() is None:
            os.kill(guard._process.pid, signal.SIGCONT)
        guard.stop()


def test_missing_startup_pin_never_becomes_healthy(tmp_path):
    guard = GuardDog({str(tmp_path / 'missing'): '0' * 64})
    try:
        assert guard.start().restricted
        assert not guard.poll().running
    finally:
        guard.stop()


def core_with_security(tmp_path, storage=None):
    from Core.core import Core
    from Core.Identity.identity import AuthenticationContext, AssuranceLevel
    from Core.Identity.security import SecurityFoundation
    from test_aliz_framework_integration import configured_core
    template, path = configured_core(tmp_path)
    security = SecurityFoundation.initialize(template._identities.owner.id)
    security.register_device('macos:fixture')
    core = Core(path, identity_registry=template._identities, security_foundation=security,
        aliz_identity=template._aliz_identity_configuration,
        aliz_constitution_binding=template._aliz_constitution_binding, storage_service=storage)
    auth = AuthenticationContext(template._identities.owner.id, AssuranceLevel.HIGH, 'macos:fixture')
    return core, path, auth


def test_core_blocks_resume_and_requires_owner_recovery(tmp_path):
    from test_aliz_domain_scaffold import runtime
    core, path, auth = core_with_security(tmp_path)
    original = path.read_bytes()
    try:
        core.start(runtime())
        path.write_bytes(original + b'\nchanged')
        with pytest.raises(RuntimeError):
            core.consume_approved_action('missing')
        path.write_bytes(original)
        with pytest.raises(RuntimeError):
            core.resume_local_session('fixture')
        with pytest.raises(PermissionError):
            core.recover_aliz_guard_dog(replace(auth, identity_id='foreign'), review_reference='review-1')
        snapshot = core.recover_aliz_guard_dog(auth, review_reference='review-1')
        assert not snapshot['restricted']
        assert core._session_safety.snapshot.state.value == 'restricted'
        core.resume_local_session('explicit-owner-resume')
        assert core._session_safety.snapshot.state.value == 'active'
    finally:
        core.stop()


def test_encrypted_incident_survives_a_new_core_instance(tmp_path):
    from Core.core import Core
    from Core.storage import StorageService
    from Platform.macOS.storage import MacOSEncryptedStoreBackend
    from test_aliz_domain_scaffold import runtime
    from test_storage import InMemoryKeyStore
    storage = StorageService(MacOSEncryptedStoreBackend(tmp_path / 'state.allis', InMemoryKeyStore()))
    storage.open(create=True)
    core, path, auth = core_with_security(tmp_path, storage)
    original = path.read_bytes()
    core.start(runtime())
    try:
        path.write_bytes(original + b'\nchanged')
        with pytest.raises(RuntimeError):
            core.consume_approved_action('missing')
        path.write_bytes(original)
    finally:
        core.stop()
    restored = Core(path, identity_registry=core._identities, security_foundation=core._security,
        aliz_identity=core._aliz_identity_configuration,
        aliz_constitution_binding=core._aliz_constitution_binding, storage_service=storage)
    try:
        with pytest.raises(RuntimeError, match='Guard Dog'):
            restored.start(runtime())
        restored.recover_aliz_guard_dog(auth, review_reference='review-after-restart')
        restored.start(runtime())
        assert not restored.aliz_domain_snapshot.preparation['guard_dog']['restricted']
    finally:
        restored.stop()
