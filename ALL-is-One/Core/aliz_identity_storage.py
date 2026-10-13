"""Owner-bound encrypted storage for an explicitly installed Alíz identity.

No bootstrap identity or trust anchor is synthesized here. The selected owner
must explicitly install reviewed data through Core before it can be restored.
"""
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
from collections.abc import Callable

from Core.records import AccessScope, Provenance, RecordMetadata, RecordType, Retention, Sensitivity, StateRecord
from Core.storage import StorageService, StorageStatus
from Governance.constitution import ConstitutionTrustBinding
from Identity.contracts import CoreIdentity


class AlizIdentityStorage:
    SOURCE = "aliz.identity.configuration.v1"

    def __init__(self, storage: StorageService, owner_id: str) -> None:
        if not isinstance(owner_id, str) or not owner_id.strip():
            raise ValueError("Identity storage requires the active Core owner.")
        self._storage = storage
        self._owner_id = owner_id
        self._record_id = "aliz.identity." + sha256(owner_id.encode()).hexdigest()

    def _validate(self, identity: CoreIdentity, binding: ConstitutionTrustBinding) -> None:
        if not isinstance(identity, CoreIdentity) or not isinstance(binding, ConstitutionTrustBinding):
            raise ValueError("Typed identity and reviewed Constitution binding required.")
        if identity.owner_relationship.owner_id != self._owner_id or binding.owner_id != self._owner_id:
            raise ValueError("Identity configuration owner mismatch.")
        if (identity.fundamental.constitution_id != binding.constitution_id
                or identity.fundamental.constitution_digest != binding.sha256_digest
                or identity.fundamental.constitution_version != binding.version):
            raise ValueError("Identity and Constitution binding disagree.")

    def install(self, identity: CoreIdentity, binding: ConstitutionTrustBinding, *, require_authorized: Callable[[], None]) -> None:
        require_authorized()
        if self._storage.info.status is not StorageStatus.READY:
            raise RuntimeError("Identity installation requires an existing encrypted store.")
        self._validate(identity, binding)
        if self.load() is not None:
            raise ValueError("An identity is already installed; replacement needs a separate reviewed migration.")
        now = datetime.now(timezone.utc)
        self._storage.save_record(StateRecord(RecordMetadata(
            record_type=RecordType.STATE, owner_id=self._owner_id, source=self.SOURCE,
            sensitivity=Sensitivity.PERSONAL, retention=Retention.UNTIL_DELETED,
            access_scope=AccessScope.PRIVATE, provenance=Provenance(self.SOURCE, path=("explicit_install",)),
            id=self._record_id, created_at=now,
        ), {"schema_version": 1, "identity_json": identity.to_json(), "constitution_binding": asdict(binding)}, now))

    def load(self) -> tuple[CoreIdentity, ConstitutionTrustBinding] | None:
        record = self._storage.load_record(self._record_id)
        if record is None:
            return None
        if (not isinstance(record, StateRecord) or record.metadata.source != self.SOURCE
                or record.metadata.owner_id != self._owner_id or record.metadata.access_scope is not AccessScope.PRIVATE):
            raise ValueError("Invalid identity configuration metadata.")
        payload = record.payload
        if set(payload) != {"schema_version", "identity_json", "constitution_binding"} or type(payload["schema_version"]) is not int or payload["schema_version"] != 1:
            raise ValueError("Invalid identity configuration schema.")
        identity = CoreIdentity.from_json(payload["identity_json"])
        binding = ConstitutionTrustBinding(**payload["constitution_binding"])
        self._validate(identity, binding)
        return identity, binding
