"""Conflict-specific, bounded clarification for COGNITION 20.45."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from re import fullmatch

from Core.response_composition import ResponseLanguage


class ExpandedClarificationReason(StrEnum):
    VALUE_CONFLICT = "value_conflict"
    GOAL_CONFLICT = "goal_conflict"
    IDENTITY_AMBIGUITY = "identity_ambiguity"
    SOCIAL_AUTHORITY_AMBIGUITY = "social_authority_ambiguity"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"


@dataclass(frozen=True, slots=True)
class ExpandedClarificationRequest:
    reason: ExpandedClarificationReason
    required_reference: str
    prompt_key: str
    prompt: str
    option_ids: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", self.required_reference):
            raise ValueError("Clarification references must be symbolic identifiers.")
        if not self.prompt_key.strip() or not self.prompt.strip():
            raise ValueError("Clarification requires a symbolic prompt and localized text.")
        if len(self.option_ids) > 8 or len(set(self.option_ids)) != len(self.option_ids):
            raise ValueError("Clarification options must be unique and bounded.")


class ClarificationExpansionService:
    def prepare(
        self,
        *,
        reason: ExpandedClarificationReason,
        required_reference: str,
        option_ids: tuple[str, ...] = (),
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> ExpandedClarificationRequest:
        return ExpandedClarificationRequest(
            reason, required_reference, f"clarification.{reason.value}",
            _PROMPTS[language][reason], option_ids,
        )


_PROMPTS = {
    ResponseLanguage.HUNGARIAN: {
        ExpandedClarificationReason.VALUE_CONFLICT: "Az értékelési szempontok ütköznek. Melyik legyen elsődleges?",
        ExpandedClarificationReason.GOAL_CONFLICT: "A célok ütköznek. Melyik célt részesítsük előnyben?",
        ExpandedClarificationReason.IDENTITY_AMBIGUITY: "Nem egyértelmű, melyik személyre vagy rendszerre gondolsz.",
        ExpandedClarificationReason.SOCIAL_AUTHORITY_AMBIGUITY: "Nem egyértelmű, ki jogosult ezt kérni. Kérlek, pontosíts.",
        ExpandedClarificationReason.INSUFFICIENT_EVIDENCE: "Nincs elég ellenőrzött információnk. Kérlek, adj további támpontot.",
    },
    ResponseLanguage.ENGLISH: {
        ExpandedClarificationReason.VALUE_CONFLICT: "The evaluation criteria conflict. Which should take priority?",
        ExpandedClarificationReason.GOAL_CONFLICT: "The goals conflict. Which goal should take priority?",
        ExpandedClarificationReason.IDENTITY_AMBIGUITY: "It is unclear which person or system you mean.",
        ExpandedClarificationReason.SOCIAL_AUTHORITY_AMBIGUITY: "It is unclear who is authorized to request this. Please clarify.",
        ExpandedClarificationReason.INSUFFICIENT_EVIDENCE: "We do not have enough verified information. Please provide another reference.",
    },
}
