"""Owner-private encrypted incident latch; never stores guarded file contents."""
from datetime import datetime, timezone
from hashlib import sha256
import json

from Core.records import AccessScope, Provenance, RecordMetadata, RecordType, Retention, Sensitivity, StateRecord
from Core.storage import StorageStatus


class GuardDogIncidentStorage:
    SOURCE = 'aliz.guard_dog.incident.v1'

    def __init__(self, storage, owner_id: str, pins):
        self._storage = storage
        self._owner = owner_id
        self._id = 'aliz.guard_dog.' + sha256(owner_id.encode()).hexdigest()
        self._binding = sha256(json.dumps(dict(pins), sort_keys=True, separators=(',', ':')).encode()).hexdigest()

    def _ready(self):
        if self._storage.info.status is not StorageStatus.READY:
            raise RuntimeError('Incident state requires ready encrypted storage.')

    def load(self):
        self._ready()
        record = self._storage.load_record(self._id)
        if record is None:
            return None
        if (not isinstance(record, StateRecord) or record.metadata.owner_id != self._owner
                or record.metadata.source != self.SOURCE or record.metadata.access_scope is not AccessScope.PRIVATE):
            raise ValueError('Invalid Guard Dog incident metadata.')
        payload = dict(record.payload)
        if (set(payload) != {'version', 'pins_digest', 'restricted', 'reason', 'review_reference'}
                or type(payload['version']) is not int or payload['version'] != 1
                or payload['pins_digest'] != self._binding or type(payload['restricted']) is not bool
                or type(payload['reason']) is not str or not 1 <= len(payload['reason']) <= 128
                or (payload['review_reference'] is not None and
                    (type(payload['review_reference']) is not str or not payload['review_reference'].strip()
                     or len(payload['review_reference']) > 256))
                or (not payload['restricted'] and payload['review_reference'] is None)):
            raise ValueError('Invalid or changed Guard Dog incident binding.')
        return payload

    def save(self, *, restricted: bool, reason: str, review_reference: str | None = None):
        self._ready()
        if (type(restricted) is not bool or type(reason) is not str or not 1 <= len(reason) <= 128
                or (not restricted and (type(review_reference) is not str or not review_reference.strip()
                                        or len(review_reference) > 256))):
            raise ValueError('Explicit incident or recovery evidence required.')
        now = datetime.now(timezone.utc)
        self._storage.save_record(StateRecord(RecordMetadata(
            record_type=RecordType.STATE, owner_id=self._owner, source=self.SOURCE,
            sensitivity=Sensitivity.PERSONAL, retention=Retention.UNTIL_DELETED,
            access_scope=AccessScope.PRIVATE, provenance=Provenance(self.SOURCE),
            id=self._id, created_at=now),
            {'version': 1, 'pins_digest': self._binding, 'restricted': restricted,
             'reason': reason, 'review_reference': review_reference}, now))
