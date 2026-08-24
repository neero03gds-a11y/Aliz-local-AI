"""Core-facing read-only query boundary for Foundation Knowledge."""

from __future__ import annotations

from collections.abc import Mapping
from types import MappingProxyType

from Core.foundation_knowledge import FoundationKnowledgeDomain, FoundationKnowledgeItem
from Core.foundation_knowledge_catalog import FoundationKnowledgeCatalog


class FoundationKnowledgeService:
    def __init__(self, catalog: FoundationKnowledgeCatalog) -> None:
        self._catalog = catalog

    def get(self, knowledge_id: str) -> FoundationKnowledgeItem | None:
        return self._catalog.by_id(knowledge_id)

    def list_domain(self, domain: FoundationKnowledgeDomain) -> tuple[FoundationKnowledgeItem, ...]:
        return self._catalog.by_domain(domain)

    def localized_statement(self, knowledge_id: str, *, locale: str = "hu") -> str | None:
        if locale not in {"hu", "en"}:
            raise ValueError("Foundation Knowledge locale must be hu or en.")
        item = self.get(knowledge_id)
        return None if item is None else item.statement[locale]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(dict(self._catalog.diagnostic()))
