from __future__ import annotations

from unittest.mock import patch

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.records import (
    AccessScope,
    KnowledgeRecord,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
)
from Core.user_vocabulary import UserVocabularyService, VocabularyTargetKind


class _InMemoryKeyStore:
    def __init__(self) -> None:
        self.keys: dict[str, bytes] = {}

    def get(self, store_id: str) -> bytes | None:
        return self.keys.get(store_id)

    def set(self, store_id: str, key: bytes) -> None:
        self.keys[store_id] = key

    def delete(self, store_id: str) -> None:
        self.keys.pop(store_id, None)


def test_user_vocabulary_rejects_reassignment_without_explicit_forget() -> None:
    service = UserVocabularyService()
    service.teach("cal", "Calendar", VocabularyTargetKind.APPLICATION, record_id="record-1")
    assert service.resolve("CAL", VocabularyTargetKind.APPLICATION).canonical_name == "Calendar"
    try:
        service.teach("cal", "Calculator", VocabularyTargetKind.APPLICATION, record_id="record-2")
    except ValueError:
        pass
    else:
        raise AssertionError("An alias must not silently change its canonical target.")


def test_user_vocabulary_restores_only_its_explicit_schema() -> None:
    record = KnowledgeRecord(
        RecordMetadata(
            RecordType.KNOWLEDGE, "owner-test", "user_vocabulary", Sensitivity.PERSONAL,
            Retention.UNTIL_DELETED, Provenance("explicit_user_teaching"), AccessScope.PRIVATE,
        ),
        {"schema": "user_vocabulary_alias.v1", "alias": "naptár", "canonical_name": "Calendar",
         "target_kind": "application"},
        "explicit_user_teaching", datetime.now(timezone.utc),
    )
    service = UserVocabularyService()
    service.restore((record,))

    entry = service.resolve("NAPTÁR", VocabularyTargetKind.APPLICATION)
    assert entry is not None
    assert entry.canonical_name == "Calendar"
    assert entry.record_id == record.metadata.id


@patch("Platform.macOS.storage.platform.system", lambda: "Darwin")
def test_user_vocabulary_record_survives_encrypted_local_storage_reopen() -> None:
    from Core.storage import StorageService
    from Platform.macOS.storage import MacOSEncryptedStoreBackend

    with TemporaryDirectory() as directory:
        keys = _InMemoryKeyStore()
        path = Path(directory) / "vocabulary.allis"
        storage = StorageService(MacOSEncryptedStoreBackend(path, keys))
        storage.open(create=True)
        record = KnowledgeRecord(
            RecordMetadata(
                RecordType.KNOWLEDGE, "owner-test", "user_vocabulary", Sensitivity.PERSONAL,
                Retention.UNTIL_DELETED, Provenance("explicit_user_teaching"), AccessScope.PRIVATE,
            ),
            {"schema": "user_vocabulary_alias.v1", "alias": "cal", "canonical_name": "Calendar",
             "target_kind": "application"},
            "explicit_user_teaching", datetime.now(timezone.utc),
        )
        storage.save_record(record)
        storage.close()

        reopened = StorageService(MacOSEncryptedStoreBackend(path, keys))
        reopened.open()
        service = UserVocabularyService()
        service.restore(item for item in reopened.restore_records() if isinstance(item, KnowledgeRecord))
        assert service.resolve("cal", VocabularyTargetKind.APPLICATION).canonical_name == "Calendar"
