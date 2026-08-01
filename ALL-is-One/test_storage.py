from __future__ import annotations

import platform
import unittest

if platform.system() != "Darwin":
    raise unittest.SkipTest("MacOSEncryptedStoreBackend can run only on macOS.")

from datetime import datetime, timedelta, timezone
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
from unittest.mock import patch

from Core.records import (
    KnowledgeRecord,
    MemoryRecord,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
)
from Core.storage import StorageProtectedError, StorageService, StorageStatus
from Platform.macOS import storage as macos_storage
from Platform.macOS.storage import MacOSEncryptedStoreBackend, MacOSKeychainKeyStore


class InMemoryKeyStore:
    def __init__(self) -> None:
        self.keys: dict[str, bytes] = {}

    def get(self, store_id: str) -> bytes | None:
        return self.keys.get(store_id)

    def set(self, store_id: str, key: bytes) -> None:
        self.keys[store_id] = key

    def delete(self, store_id: str) -> None:
        self.keys.pop(store_id, None)


def test_keychain_helper_is_compiled_once_and_reused() -> None:
    with TemporaryDirectory() as directory:
        executable = Path(directory) / "storage-keychain-v1"
        keychain = MacOSKeychainKeyStore(
            swift_binary="/usr/bin/swift",
            swift_compiler="/usr/bin/swiftc",
            helper_cache=executable,
        )

        def compile_helper(command: list[str], **_kwargs: object) -> CompletedProcess[str]:
            Path(command[-1]).write_text("native helper", encoding="utf-8")
            return CompletedProcess(command, 0, "", "")

        with patch.object(macos_storage.subprocess, "run", side_effect=compile_helper) as run:
            assert keychain._helper_command() == [str(executable)]
            assert keychain._helper_command() == [str(executable)]

        assert run.call_count == 1
        assert executable.stat().st_mode & 0o777 == 0o700


def _memory(retention: Retention = Retention.PERSISTENT, *, expires_at: datetime | None = None) -> MemoryRecord:
    return MemoryRecord(
        RecordMetadata(
            record_type=RecordType.MEMORY,
            owner_id="owner-test",
            source="test.storage",
            sensitivity=Sensitivity.PERSONAL,
            retention=retention,
            expires_at=expires_at,
            provenance=Provenance("test.storage"),
        ),
        {"value": "persistent test content"},
        datetime.now(timezone.utc),
    )


def _knowledge() -> KnowledgeRecord:
    return KnowledgeRecord(
        RecordMetadata(
            record_type=RecordType.KNOWLEDGE,
            owner_id="owner-test",
            source="test.storage",
            sensitivity=Sensitivity.NORMAL,
            retention=Retention.UNTIL_DELETED,
            provenance=Provenance("test.storage"),
        ),
        {"statement": "test knowledge"},
        "test://knowledge",
        confidence=0.75,
    )


def test_encrypted_store_persists_business_records_without_plaintext() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "store.allis"
        keys = InMemoryKeyStore()
        storage = StorageService(MacOSEncryptedStoreBackend(path, keys))

        assert storage.open(create=True).status is StorageStatus.READY
        memory = _memory()
        knowledge = _knowledge()
        storage.save_record(memory)
        storage.save_record(knowledge)
        storage.close()

        assert b"persistent test content" not in path.read_bytes()
        reopened = StorageService(MacOSEncryptedStoreBackend(path, keys))
        assert reopened.open().status is StorageStatus.READY
        assert reopened.load_record(memory.metadata.id) == memory
        assert reopened.load_record(knowledge.metadata.id) == knowledge


def test_missing_store_remains_uninitialized_until_explicit_creation() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "store.allis"
        storage = StorageService(MacOSEncryptedStoreBackend(path, InMemoryKeyStore()))

        assert storage.open().status is StorageStatus.UNINITIALIZED
        assert not path.exists()


def test_session_records_are_never_persisted_and_expired_temporary_records_are_purged() -> None:
    with TemporaryDirectory() as directory:
        storage = StorageService(MacOSEncryptedStoreBackend(Path(directory) / "store.allis", InMemoryKeyStore()))
        storage.open(create=True)
        session = _memory(Retention.SESSION)
        try:
            storage.save_record(session)
        except ValueError:
            pass
        else:
            raise AssertionError("Session records must not be persisted.")

        future = datetime.now(timezone.utc) + timedelta(seconds=1)
        temporary = _memory(Retention.TEMPORARY, expires_at=future)
        storage.save_record(temporary)
        assert storage.load_record(temporary.metadata.id) == temporary
        removed = storage.purge_expired(now=future + timedelta(seconds=1))
        assert removed == (temporary.metadata.id,)
        assert storage.load_record(temporary.metadata.id) is None


def test_tampered_or_keyless_store_enters_protected_mode_without_overwrite() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "store.allis"
        keys = InMemoryKeyStore()
        storage = StorageService(MacOSEncryptedStoreBackend(path, keys))
        storage.open(create=True)
        storage.save_record(_memory())
        original = path.read_bytes()

        tampered = bytearray(original)
        tampered[-1] = tampered[-1] ^ 1
        path.write_bytes(tampered)
        protected = StorageService(MacOSEncryptedStoreBackend(path, keys))
        assert protected.open().status is StorageStatus.PROTECTED
        assert path.read_bytes() == bytes(tampered)
        try:
            protected.save_record(_knowledge())
        except StorageProtectedError:
            pass
        else:
            raise AssertionError("Protected storage must reject writes.")

        keyless = StorageService(MacOSEncryptedStoreBackend(path, InMemoryKeyStore()))
        assert keyless.open().status is StorageStatus.PROTECTED


def test_interrupted_write_preserves_the_previous_main_store() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "store.allis"
        keys = InMemoryKeyStore()
        storage = StorageService(MacOSEncryptedStoreBackend(path, keys))
        storage.open(create=True)
        first = _memory()
        storage.save_record(first)

        original_replace = macos_storage.os.replace
        macos_storage.os.replace = lambda _source, _target: (_ for _ in ()).throw(OSError("interrupted"))
        try:
            storage.save_record(_knowledge())
        except StorageProtectedError:
            pass
        else:
            raise AssertionError("An interrupted write must report protected storage.")
        finally:
            macos_storage.os.replace = original_replace

        reopened = StorageService(MacOSEncryptedStoreBackend(path, keys))
        assert reopened.open().status is StorageStatus.READY
        assert reopened.load_record(first.metadata.id) == first


def test_unknown_store_version_enters_protected_mode() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "store.allis"
        keys = InMemoryKeyStore()
        storage = StorageService(MacOSEncryptedStoreBackend(path, keys))
        storage.open(create=True)
        document = __import__("json").loads(path.read_text(encoding="utf-8"))
        document["format_version"] = 999
        path.write_text(__import__("json").dumps(document), encoding="utf-8")

        reopened = StorageService(MacOSEncryptedStoreBackend(path, keys))
        assert reopened.open().status is StorageStatus.PROTECTED
