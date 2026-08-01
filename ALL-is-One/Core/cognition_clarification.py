"""Bounded clarification requests for Cognition 20.16."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from re import fullmatch

from Core.response_composition import ResponseLanguage


class ClarificationReason(StrEnum):
    MISSING_INFORMATION = "missing_information"
    CONFLICTED_INFORMATION = "conflicted_information"
    AMBIGUOUS_TARGET = "ambiguous_target"


@dataclass(frozen=True, slots=True)
class ClarificationRequest:
    reason: ClarificationReason
    required_field: str
    prompt: str
    options: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}", self.required_field):
            raise ValueError("Clarification fields must use symbolic identifiers.")
        if not self.prompt.strip():
            raise ValueError("Clarification requests require a prompt.")
        if len(set(self.options)) != len(self.options):
            raise ValueError("Clarification options must be unique.")
        if any(not item.strip() or len(item) > 200 for item in self.options):
            raise ValueError("Clarification options must be bounded text.")


class CognitionClarificationService:
    def prepare(
        self,
        *,
        reason: ClarificationReason,
        required_field: str,
        options: tuple[str, ...] = (),
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> ClarificationRequest:
        prompt = _PROMPTS[language][reason]
        return ClarificationRequest(reason, required_field, prompt, options)


_PROMPTS = {
    ResponseLanguage.HUNGARIAN: {
        ClarificationReason.MISSING_INFORMATION: "Ehhez még egy információra van szükségem.",
        ClarificationReason.CONFLICTED_INFORMATION: "Ellentmondó információkat találtam; kérlek, pontosíts.",
        ClarificationReason.AMBIGUOUS_TARGET: "Több lehetséges cél van; kérlek, válassz.",
    },
    ResponseLanguage.ENGLISH: {
        ClarificationReason.MISSING_INFORMATION: "I need one more piece of information.",
        ClarificationReason.CONFLICTED_INFORMATION: "I found conflicting information; please clarify.",
        ClarificationReason.AMBIGUOUS_TARGET: "There are multiple possible targets; please choose.",
    },
}
