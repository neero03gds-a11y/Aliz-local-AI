from datetime import datetime, timezone

import pytest

from Core.framework_state_storage import EncryptedFrameworkStatePort
from Core.storage import StorageService, StorageStatus
from Knowledge.framework import AccessScope
from Memory import MemoryDomain, MemoryKind
from Platform.macOS.storage import MacOSEncryptedStoreBackend
from test_storage import InMemoryKeyStore


def test_memory_checkpoint_uses_encrypted_store_and_preserves_scope(tmp_path):
    path = tmp_path / "fixture.allis"
    keys = InMemoryKeyStore()
    storage = StorageService(MacOSEncryptedStoreBackend(path, keys))
    assert storage.open(create=True).status is StorageStatus.READY
    scope = AccessScope("fixture-owner", "fixture-project")
    port = EncryptedFrameworkStatePort(storage, scope=scope, require_authorized=lambda: None)
    memory = MemoryDomain(); memory.start(persistence_available=True)
    item = memory.store.add(scope=scope, kind=MemoryKind.PERSONAL, summary="Private fixture content",
        source_references=("fixture-source",), created_at=datetime.now(timezone.utc))
    checksum = memory.store.checkpoint(port, "memory", scope=scope)
    memory.stop()
    storage.close()
    assert b"Private fixture content" not in path.read_bytes()
    assert storage.open(create=False).status is StorageStatus.READY
    memory.start(persistence_available=True)
    memory.store.restore_checkpoint(port, "memory", scope=scope, expected_checksum=checksum)
    restored = memory.store.retrieve(scope=scope)
    assert len(restored) == 1 and restored[0].entry_id == item.entry_id
    wrong_scope = AccessScope("other-owner", "fixture-project")
    other_port = EncryptedFrameworkStatePort(storage, scope=wrong_scope, require_authorized=lambda: None)
    with pytest.raises(KeyError):
        other_port.load("memory")
    with pytest.raises(ValueError, match="owner/project"):
        other_port.save("memory", memory.store.export_state(scope=scope))
    memory.stop(); storage.close()


def test_checkpoint_calls_live_authorization_and_never_initializes_storage(tmp_path):
    storage = StorageService(MacOSEncryptedStoreBackend(tmp_path / "fixture.allis", InMemoryKeyStore()))
    def denied():
        raise PermissionError("Owner session is no longer authorized.")
    port = EncryptedFrameworkStatePort(storage, scope=AccessScope("owner", None), require_authorized=denied)
    with pytest.raises(PermissionError):
        port.load("memory")
    assert not (tmp_path / "fixture.allis").exists()


def test_authorized_checkpoint_still_rejects_unopened_storage(tmp_path):
    storage = StorageService(MacOSEncryptedStoreBackend(tmp_path / "fixture.allis", InMemoryKeyStore()))
    port = EncryptedFrameworkStatePort(storage, scope=AccessScope("owner", None), require_authorized=lambda: None)
    with pytest.raises(RuntimeError, match="already-open"):
        port.load("memory")


def test_core_checkpoint_facade_roundtrip_and_wrong_digest(tmp_path):
    from Core.core import Core
    from Core.Identity.identity import IdentityRegistry, AuthenticationContext, AssuranceLevel
    from Core.Identity.security import SecurityFoundation
    from test_aliz_domain_scaffold import constitution, runtime
    owners = IdentityRegistry.initialize_owner("Fixture owner")
    security = SecurityFoundation.initialize(owners.owner.id)
    security.register_device("macos:fixture")
    storage = StorageService(MacOSEncryptedStoreBackend(tmp_path / "core.allis", InMemoryKeyStore()))
    storage.open(create=True)
    core = Core(constitution(tmp_path), identity_registry=owners,
        security_foundation=security, storage_service=storage)
    auth = AuthenticationContext(owners.owner.id, AssuranceLevel.HIGH, "macos:fixture")
    core.start(runtime())
    checksum = core.checkpoint_aliz_framework("memory", "checkpoint", auth, project_id="project")
    core.stop(); core.start(runtime())
    core.restore_aliz_framework("memory", "checkpoint", auth, project_id="project", expected_checksum=checksum)
    with pytest.raises(ValueError, match="digest"):
        core.restore_aliz_framework("memory", "checkpoint", auth, project_id="project", expected_checksum="0" * 64)
    assert core.aliz_workspace(auth, project_id="project").retrieve_memory() == ()
    core.stop()


def test_explicit_identity_install_survives_a_new_core_and_pins_constitution(tmp_path):
    from Core.core import Core
    from Core.Identity.identity import AuthenticationContext, AssuranceLevel
    from Core.Identity.security import SecurityFoundation
    from test_aliz_framework_integration import configured_core
    from test_aliz_domain_scaffold import runtime
    template, path = configured_core(tmp_path)
    owners = template._identities
    identity, binding = template._aliz_identity_configuration, template._aliz_constitution_binding
    security = SecurityFoundation.initialize(owners.owner.id)
    security.register_device("macos:fixture")
    auth = AuthenticationContext(owners.owner.id, AssuranceLevel.HIGH, "macos:fixture")
    storage = StorageService(MacOSEncryptedStoreBackend(tmp_path / "identity.allis", InMemoryKeyStore()))
    storage.open(create=True)
    def new_core():
        return Core(path, identity_registry=owners, security_foundation=security, storage_service=storage)
    core = new_core(); core.start(runtime())
    core.install_aliz_identity(identity, binding, auth)
    assert core.aliz_domain_snapshot.identity["binding_current"]
    with pytest.raises(ValueError, match="already configured"):
        core.install_aliz_identity(identity, binding, auth)
    core.stop()
    core = new_core(); core.start(runtime())
    assert core.aliz_domain_snapshot.identity["continuity_digest"] == identity.continuity_digest
    assert core.aliz_domain_snapshot.governance["restricted"] is False
    core.stop()
    path.write_text(path.read_text() + "\nChanged constitution")
    with pytest.raises(RuntimeError, match="did not verify"):
        new_core().start(runtime())
    storage.close()
