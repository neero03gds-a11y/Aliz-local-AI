"""Complete, queryable Foundation Knowledge catalog for KNOWLEDGE 21.2."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType

from Core.foundation_knowledge import FoundationKnowledgeDomain, FoundationKnowledgeItem, FoundationKnowledgePack


@dataclass(frozen=True, slots=True)
class FoundationKnowledgeCatalog:
    items: Mapping[str, FoundationKnowledgeItem]
    pack_ids: tuple[str, ...]
    minimum_item_count: int

    def __post_init__(self) -> None:
        object.__setattr__(self, "items", MappingProxyType(dict(self.items)))

    def by_id(self, knowledge_id: str) -> FoundationKnowledgeItem | None:
        return self.items.get(knowledge_id)

    def by_domain(self, domain: FoundationKnowledgeDomain) -> tuple[FoundationKnowledgeItem, ...]:
        return tuple(item for item in self.items.values() if item.domain is domain)

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "pack_count": len(self.pack_ids), "item_count": len(self.items),
            "minimum_item_count": self.minimum_item_count,
            "minimum_complete": len(self.items) >= self.minimum_item_count,
            "read_only": True, "grants_authority": False,
        })


class FoundationKnowledgeCatalogService:
    def build(self, paths: Iterable[str | Path], *, minimum_item_count: int = 80) -> FoundationKnowledgeCatalog:
        if minimum_item_count < 1:
            raise ValueError("Foundation Knowledge minimum must be positive.")
        packs = tuple(FoundationKnowledgePack.load(path) for path in paths)
        if not packs or len({pack.pack_id for pack in packs}) != len(packs):
            raise ValueError("Foundation Knowledge catalog requires unique packs.")
        items = {item.knowledge_id: item for pack in packs for item in pack.items}
        expected_count = sum(len(pack.items) for pack in packs)
        if len(items) != expected_count:
            raise ValueError("Foundation Knowledge catalog contains duplicate knowledge identifiers.")
        if len(items) < minimum_item_count:
            raise ValueError("Foundation Knowledge catalog has not reached its required minimum.")
        missing = tuple(domain.value for domain in FoundationKnowledgeDomain if not any(item.domain is domain for item in items.values()))
        if missing:
            raise ValueError("Foundation Knowledge catalog lacks required domains: " + ", ".join(missing))
        return FoundationKnowledgeCatalog(items, tuple(pack.pack_id for pack in packs), minimum_item_count)
