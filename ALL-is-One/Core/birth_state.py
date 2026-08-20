"""Read-only Foundation Knowledge birth-state loader for KNOWLEDGE 21.3."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from types import MappingProxyType

from Core.foundation_knowledge import FoundationKnowledgePack


@dataclass(frozen=True, slots=True)
class BirthStateSnapshot:
    pack_ids: tuple[str, ...]
    pack_versions: tuple[str, ...]
    item_count: int
    source_digests: tuple[str, ...]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "pack_ids": self.pack_ids,
            "pack_versions": self.pack_versions,
            "item_count": self.item_count,
            "source_digest_count": len(self.source_digests),
            "read_only": True,
            "canonical_write": False,
            "execution_enabled": False,
        })


class BirthStateLoader:
    def load(self, paths: Iterable[str | Path]) -> BirthStateSnapshot:
        values = tuple(Path(path) for path in paths)
        if not values or len(values) > 16:
            raise ValueError("Birth State requires 1 to 16 Foundation Knowledge packs.")
        packs = tuple(FoundationKnowledgePack.load(path) for path in values)
        if len({pack.pack_id for pack in packs}) != len(packs):
            raise ValueError("Birth State pack identifiers must be unique.")
        knowledge_ids = tuple(item.knowledge_id for pack in packs for item in pack.items)
        if len(set(knowledge_ids)) != len(knowledge_ids):
            raise ValueError("Birth State knowledge identifiers must be unique across packs.")
        return BirthStateSnapshot(
            tuple(pack.pack_id for pack in packs),
            tuple(pack.version for pack in packs),
            len(knowledge_ids),
            tuple(sha256(path.read_bytes()).hexdigest() for path in values),
        )
