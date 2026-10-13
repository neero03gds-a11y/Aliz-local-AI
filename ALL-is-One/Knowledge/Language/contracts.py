"""Language knowledge identities used by proposed concept links."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LexemeReference:
    language_tag: str
    lemma: str

    def __post_init__(self) -> None:
        if not self.language_tag.strip() or not self.lemma.strip():
            raise ValueError("Lexeme references require language and lemma.")


@dataclass(frozen=True, slots=True)
class SenseReference:
    lexeme: LexemeReference
    sense_id: str

    def __post_init__(self) -> None:
        if not isinstance(self.lexeme, LexemeReference) or not self.sense_id.strip():
            raise ValueError("Sense references require a stable sense id.")
