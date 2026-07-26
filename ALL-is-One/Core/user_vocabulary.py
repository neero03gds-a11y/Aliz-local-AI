"""Core-owned, session-local vocabulary aliases with explicit teaching only."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
import unicodedata
from typing import Iterable

from Core.records import KnowledgeRecord


class VocabularyTargetKind(StrEnum):
    APPLICATION = "application"


@dataclass(frozen=True, slots=True)
class UserVocabularyEntry:
    """One user-confirmed alias to a canonical, locally verified name."""

    alias: str
    canonical_name: str
    target_kind: VocabularyTargetKind
    record_id: str | None = None

    def __post_init__(self) -> None:
        if not self.alias.strip() or not self.canonical_name.strip():
            raise ValueError("Vocabulary aliases require an alias and a canonical name.")


class UserVocabularyService:
    """Keep explicit vocabulary locally; it never learns from provider output."""

    def __init__(self) -> None:
        self._entries: dict[tuple[VocabularyTargetKind, str], UserVocabularyEntry] = {}

    def teach(
        self, alias: str, canonical_name: str, target_kind: VocabularyTargetKind, *, record_id: str | None = None
    ) -> UserVocabularyEntry:
        entry = UserVocabularyEntry(alias.strip(), canonical_name.strip(), target_kind, record_id)
        key = (target_kind, self._key(entry.alias))
        existing = self._entries.get(key)
        if existing is not None:
            if self._key(existing.canonical_name) != self._key(entry.canonical_name):
                raise ValueError("Forget the existing alias before assigning it to another target.")
            return existing
        self._entries[key] = entry
        return entry

    def resolve(self, alias: str, target_kind: VocabularyTargetKind) -> UserVocabularyEntry | None:
        return self._entries.get((target_kind, self._key(alias)))

    def list(self, target_kind: VocabularyTargetKind | None = None) -> tuple[UserVocabularyEntry, ...]:
        return tuple(
            sorted(
                (entry for entry in self._entries.values() if target_kind is None or entry.target_kind is target_kind),
                key=lambda entry: (entry.target_kind.value, self._key(entry.alias), self._key(entry.canonical_name)),
            )
        )

    def forget(self, alias: str, target_kind: VocabularyTargetKind) -> bool:
        return self.forget_entry(alias, target_kind) is not None

    def forget_entry(self, alias: str, target_kind: VocabularyTargetKind) -> UserVocabularyEntry | None:
        return self._entries.pop((target_kind, self._key(alias)), None)

    def restore(self, records: Iterable[KnowledgeRecord]) -> None:
        """Restore only explicit, schema-versioned local vocabulary records."""
        for record in records:
            if record.metadata.source != "user_vocabulary" or record.payload.get("schema") != "user_vocabulary_alias.v1":
                continue
            alias, canonical_name, target_kind = (
                record.payload.get("alias"), record.payload.get("canonical_name"), record.payload.get("target_kind")
            )
            if not all(isinstance(value, str) for value in (alias, canonical_name, target_kind)):
                continue
            try:
                self.teach(alias, canonical_name, VocabularyTargetKind(target_kind), record_id=record.metadata.id)
            except ValueError:
                continue

    @staticmethod
    def _key(value: str) -> str:
        return " ".join(unicodedata.normalize("NFKC", value).casefold().split())
