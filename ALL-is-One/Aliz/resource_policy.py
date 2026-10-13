"""Connect knowledge staging to exact, reviewed Governance resource versions."""
from __future__ import annotations

from Governance.domain import GovernanceDomain
from Governance.resources import ResourceKey, ResourceUse as GovernedUse
from Knowledge.framework import ResourceUse, SourceStamp


class KnowledgeResourcePolicy:
    def __init__(self, governance: GovernanceDomain) -> None:
        self._governance = governance

    def allows(self, source: SourceStamp, purpose: ResourceUse) -> bool:
        key = ResourceKey(source.source_id, source.version)
        record = next((r for r in self._governance.resource_snapshot if r.spec.key == key), None)
        if record is None or record.spec.sha256_digest != source.content_sha256:
            return False
        license_ref = record.spec.license_reference
        if license_ref is None or source.license_reference != f"{license_ref.key.resource_id}@{license_ref.key.version}":
            return False
        uses = {
            ResourceUse.REFERENCE: (GovernedUse.KNOWLEDGE_INGESTION,),
            ResourceUse.TRAINING: (GovernedUse.TRAINING,),
            ResourceUse.EVALUATION: (GovernedUse.READ, GovernedUse.KNOWLEDGE_INGESTION),
            ResourceUse.DISTRIBUTION: (GovernedUse.DISTRIBUTION,),
        }[purpose]
        return all(self._governance.can_use_resource(key, use) for use in uses)
