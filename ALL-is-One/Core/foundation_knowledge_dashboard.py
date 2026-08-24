"""Payload-free Dashboard read model for Foundation Knowledge readiness."""

from __future__ import annotations

from collections.abc import Mapping
from types import MappingProxyType

from Core.birth_state import BirthStateSnapshot
from Core.foundation_knowledge import FoundationKnowledgeDomain
from Core.foundation_knowledge_catalog import FoundationKnowledgeCatalog
from Core.foundation_knowledge_release import FoundationKnowledgeRelease


class FoundationKnowledgeDashboardSnapshotService:
    def build(
        self, catalog: FoundationKnowledgeCatalog, release: FoundationKnowledgeRelease,
        birth_state: BirthStateSnapshot, *, integrity_verified: bool, locale: str = "hu",
    ) -> Mapping[str, object]:
        if locale not in {"hu", "en"}:
            raise ValueError("Foundation Knowledge Dashboard locale must be hu or en.")
        domains = tuple({
            "id": domain.value,
            "label": _DOMAIN_LABELS[locale][domain],
            "item_count": len(catalog.by_domain(domain)),
        } for domain in FoundationKnowledgeDomain)
        return MappingProxyType({
            "schema": "foundation_knowledge_dashboard.v1",
            "label": "Alaptudás" if locale == "hu" else "Foundation Knowledge",
            "status": "verified" if integrity_verified else "unknown",
            "item_count": len(catalog.items), "minimum_item_count": catalog.minimum_item_count,
            "pack_count": len(release.pack_ids), "birth_state_item_count": birth_state.item_count,
            "domains": domains, "read_only": True, "grants_authority": False,
            "contains_payload": False, "personal_acceptance": False,
        })


_DOMAIN_LABELS = {
    "hu": {
        FoundationKnowledgeDomain.SELF_AND_SYSTEM: "Önkép és rendszer",
        FoundationKnowledgeDomain.EPISTEMICS: "Ismeretelmélet",
        FoundationKnowledgeDomain.WORLD: "Világ",
        FoundationKnowledgeDomain.HUMAN: "Ember",
        FoundationKnowledgeDomain.RELATIONSHIPS: "Kapcsolatok",
        FoundationKnowledgeDomain.SAFETY: "Biztonság",
        FoundationKnowledgeDomain.COMPUTING: "Számítástechnika",
        FoundationKnowledgeDomain.COMMUNICATION: "Kommunikáció",
    },
    "en": {domain: domain.value.replace("_", " ").title() for domain in FoundationKnowledgeDomain},
}
