"""Explicit encrypted persistence adapter for non-canonical Alíz checkpoints.

The owning Core/application supplies a live authorization/lifecycle check. The
port never initializes a store, issues authorization, or creates KnowledgeRecord
or MemoryRecord objects. Checkpoints remain private STATE data.
"""
from __future__ import annotations

from collections.abc import Callable, Mapping
from datetime import datetime, timezone
from hashlib import sha256
import hmac
import json

from Core.records import AccessScope as RecordScope, Provenance, RecordMetadata, RecordType, Retention, Sensitivity, StateRecord
from Core.storage import StorageService, StorageStatus
from Knowledge.framework import AccessScope
from Knowledge.state import encode


class EncryptedFrameworkStatePort:
    SOURCE = "aliz.framework.checkpoint.v1"
    MAX_BYTES = 8 * 1024 * 1024
    DOMAINS = {"knowledge", "memory", "learning", "competencies"}

    def __init__(self, storage: StorageService, *, scope: AccessScope,
                 require_authorized: Callable[[], None]) -> None:
        if not isinstance(scope, AccessScope) or not callable(require_authorized):
            raise ValueError("A fixed owner/project scope and live authorization check are required.")
        self._storage = storage
        self._scope = scope
        self._guard = require_authorized

    def _record_id(self, key: str) -> str:
        if not isinstance(key, str) or not key.strip() or len(key) > 256:
            raise ValueError("Checkpoint keys must be bounded, non-empty strings.")
        identity = json.dumps((self._scope.owner_id, self._scope.project_id, key), ensure_ascii=False)
        return "aliz.framework." + sha256(identity.encode()).hexdigest()

    def _check(self) -> None:
        self._guard()
        if self._storage.info.status is not StorageStatus.READY:
            raise RuntimeError("Framework checkpoints require an already-open encrypted store.")

    def _validated_copy(self, state: Mapping[str, object]) -> dict:
        if not isinstance(state, Mapping):
            raise ValueError("Checkpoint must be a mapping.")
        encoded = json.dumps(dict(state), ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
        if len(encoded.encode()) > self.MAX_BYTES:
            raise ValueError("Checkpoint exceeds storage limit.")
        value = json.loads(encoded)
        if set(value) != {"schema_version", "domain", "scope", "payload", "sha256"}:
            raise ValueError("Invalid checkpoint envelope.")
        if type(value["schema_version"]) is not int or value["schema_version"] != 1 or value["domain"] not in self.DOMAINS:
            raise ValueError("Unknown checkpoint schema/domain.")
        if value["scope"] != encode(self._scope):
            raise ValueError("Checkpoint does not belong to this owner/project.")
        body = {k: value[k] for k in ("schema_version", "domain", "scope", "payload")}
        digest = sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()
        if not isinstance(value["sha256"], str) or not hmac.compare_digest(digest, value["sha256"]):
            raise ValueError("Checkpoint checksum mismatch.")
        return value

    def save(self, key: str, state: Mapping[str, object]) -> None:
        self._check()
        record_id = self._record_id(key)
        value = self._validated_copy(state)
        now = datetime.now(timezone.utc)
        self._storage.save_record(StateRecord(RecordMetadata(
            record_type=RecordType.STATE, owner_id=self._scope.owner_id,
            source=self.SOURCE, sensitivity=Sensitivity.PERSONAL,
            retention=Retention.UNTIL_DELETED, access_scope=RecordScope.PRIVATE,
            provenance=Provenance(self.SOURCE, path=("checkpoint", value["domain"])),
            id=record_id, created_at=now,
        ), {"checkpoint": value, "key": key, "project_id": self._scope.project_id}, now))

    def load(self, key: str) -> Mapping[str, object]:
        self._check()
        record = self._storage.load_record(self._record_id(key))
        if record is None:
            raise KeyError("No checkpoint exists in this scope.")
        if (not isinstance(record, StateRecord) or record.metadata.owner_id != self._scope.owner_id
                or record.metadata.source != self.SOURCE or record.metadata.access_scope is not RecordScope.PRIVATE
                or record.payload.get("key") != key or record.payload.get("project_id") != self._scope.project_id):
            raise ValueError("Checkpoint metadata binding mismatch.")
        return self._validated_copy(record.payload["checkpoint"])
