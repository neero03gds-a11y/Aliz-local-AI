"""Release-bound Foundation Knowledge catalog for KNOWLEDGE 21.5."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from types import MappingProxyType

from Core.foundation_knowledge import FoundationKnowledgePack


@dataclass(frozen=True, slots=True)
class FoundationKnowledgeRelease:
    release_id: str
    locale_ids: tuple[str, ...]
    pack_ids: tuple[str, ...]
    pack_digests: tuple[str, ...]
    item_count: int

    def __post_init__(self) -> None:
        if not self.release_id.strip() or self.locale_ids != ("hu", "en"):
            raise ValueError("Foundation Knowledge release requires identity and exact hu/en locales.")
        if len(self.pack_ids) != len(self.pack_digests) or len(set(self.pack_ids)) != len(self.pack_ids):
            raise ValueError("Foundation Knowledge release packs must be unique and digest-bound.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "release_id": self.release_id,
            "locales": self.locale_ids,
            "pack_count": len(self.pack_ids),
            "item_count": self.item_count,
            "digest_algorithm": "sha256",
            "read_only": True,
            "release_accepted": False,
        })


class FoundationKnowledgeReleaseService:
    def bind(self, release_id: str, paths: Iterable[str | Path]) -> FoundationKnowledgeRelease:
        values = tuple(Path(path) for path in paths)
        if not values:
            raise ValueError("A Foundation Knowledge release cannot be empty.")
        packs = tuple(FoundationKnowledgePack.load(path) for path in values)
        all_ids = tuple(item.knowledge_id for pack in packs for item in pack.items)
        if len(set(all_ids)) != len(all_ids):
            raise ValueError("Foundation Knowledge release contains duplicate knowledge identifiers.")
        return FoundationKnowledgeRelease(
            release_id, ("hu", "en"), tuple(pack.pack_id for pack in packs),
            tuple(sha256(path.read_bytes()).hexdigest() for path in values), len(all_ids),
        )
