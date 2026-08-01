"""Local, evidence-bound response composition for Cognition 20.5.

The composer turns labelled CognitionStatement objects into a small set of
language-neutral response segments and renders those segments with an
explicit local language profile.  It does not call an AI provider, invent
facts, persist text, approve actions or execute operations.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from types import MappingProxyType
from typing import TypeAlias
from uuid import uuid4

from Core.cognition_evidence import (
    CognitionStatement,
    CognitionTruthStatus,
)


ResponseScalar: TypeAlias = str | int | float | bool | None


class ResponseSegmentKind(StrEnum):
    FACT = "fact"
    INFERENCE = "inference"
    UNCERTAINTY = "uncertainty"
    SUGGESTION = "suggestion"


class ResponseLanguage(StrEnum):
    HUNGARIAN = "hu-HU"
    ENGLISH = "en-US"


class ResponseStyle(StrEnum):
    CONCISE = "concise"


@dataclass(frozen=True, slots=True)
class ResponseLanguageProfile:
    language: ResponseLanguage = ResponseLanguage.HUNGARIAN
    style: ResponseStyle = ResponseStyle.CONCISE


@dataclass(frozen=True, slots=True)
class ResponseSegment:
    kind: ResponseSegmentKind
    subject_id: str
    predicate: str
    value: ResponseScalar
    statement_id: str
    evidence_ids: tuple[str, ...]
    confidence: float

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.subject_id, self.predicate, self.statement_id)):
            raise ValueError("Response segments require subject, predicate and statement id.")
        if not self.evidence_ids or any(not item.strip() for item in self.evidence_ids):
            raise ValueError("Response segments require evidence identifiers.")
        if len(set(self.evidence_ids)) != len(self.evidence_ids):
            raise ValueError("Response segment evidence identifiers must be unique.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Response segment confidence must be between 0.0 and 1.0.")
        _validate_scalar(self.value)


@dataclass(frozen=True, slots=True)
class ComposedResponse:
    segments: tuple[ResponseSegment, ...]
    text: str
    profile: ResponseLanguageProfile
    response_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not self.segments:
            raise ValueError("A composed response requires at least one segment.")
        if not self.text.strip() or not self.response_id.strip():
            raise ValueError("A composed response requires text and an identifier.")

    @property
    def used_provider(self) -> bool:
        return False

    @property
    def is_canonical(self) -> bool:
        return False

    def diagnostic(self) -> Mapping[str, object]:
        """Describe composition without exposing response or payload values."""
        return MappingProxyType(
            {
                "response_id": self.response_id,
                "language": self.profile.language.value,
                "style": self.profile.style.value,
                "segment_count": len(self.segments),
                "segment_kinds": tuple(segment.kind.value for segment in self.segments),
                "statement_ids": tuple(segment.statement_id for segment in self.segments),
                "evidence_count": len(
                    {evidence_id for segment in self.segments for evidence_id in segment.evidence_ids}
                ),
                "used_provider": False,
                "is_canonical": False,
            }
        )


class ResponseCompositionService:
    """Compose deterministic local text from labelled cognition statements."""

    def compose(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        profile: ResponseLanguageProfile = ResponseLanguageProfile(),
        subject_ids: Mapping[str, str] | None = None,
    ) -> ComposedResponse:
        if not statements:
            raise ValueError("Response composition requires at least one cognition statement.")
        if any(not isinstance(statement, CognitionStatement) for statement in statements):
            raise TypeError("Response composition accepts CognitionStatement objects only.")

        explicit_subjects = subject_ids or {}
        segments = tuple(
            self._segment(statement, explicit_subjects.get(statement.statement_id))
            for statement in statements
        )
        text = "\n".join(self._render(segment, profile) for segment in segments)
        return ComposedResponse(segments, text, profile)

    @staticmethod
    def _segment(statement: CognitionStatement, explicit_subject_id: str | None) -> ResponseSegment:
        if len(statement.payload) != 1:
            raise ValueError("The first response contract accepts one labelled payload field per statement.")
        predicate, value = next(iter(statement.payload.items()))
        _validate_scalar(value)
        subject_id = explicit_subject_id or statement.metadata.get(
            "conclusion_subject_id", statement.metadata.get("subject_id")
        )
        if subject_id is None or not subject_id.strip():
            raise ValueError("Response composition requires an explicit subject id in statement metadata.")
        kind = _SEGMENT_KIND_BY_TRUTH_STATUS[statement.truth_status]
        return ResponseSegment(
            kind=kind,
            subject_id=subject_id,
            predicate=str(predicate),
            value=value,
            statement_id=statement.statement_id,
            evidence_ids=tuple(reference.evidence_id for reference in statement.evidence),
            confidence=statement.confidence,
        )

    @staticmethod
    def _render(segment: ResponseSegment, profile: ResponseLanguageProfile) -> str:
        value = _format_value(segment.value, profile.language)
        template = _TEMPLATES[profile.language][segment.kind]
        return template.format(subject=segment.subject_id, predicate=segment.predicate, value=value)


_SEGMENT_KIND_BY_TRUTH_STATUS = {
    CognitionTruthStatus.SOURCED: ResponseSegmentKind.FACT,
    CognitionTruthStatus.DERIVED: ResponseSegmentKind.INFERENCE,
    CognitionTruthStatus.UNTRUSTED: ResponseSegmentKind.UNCERTAINTY,
    CognitionTruthStatus.PROPOSED: ResponseSegmentKind.SUGGESTION,
}


_TEMPLATES = {
    ResponseLanguage.HUNGARIAN: {
        ResponseSegmentKind.FACT: "Ellenőrzött tény — {subject}: {predicate} = {value}.",
        ResponseSegmentKind.INFERENCE: "Következtetés — {subject}: {predicate} = {value}.",
        ResponseSegmentKind.UNCERTAINTY: "Nem ellenőrzött állítás — {subject}: {predicate} = {value}.",
        ResponseSegmentKind.SUGGESTION: "Javaslat — {subject}: {predicate} = {value}.",
    },
    ResponseLanguage.ENGLISH: {
        ResponseSegmentKind.FACT: "Verified fact — {subject}: {predicate} = {value}.",
        ResponseSegmentKind.INFERENCE: "Inference — {subject}: {predicate} = {value}.",
        ResponseSegmentKind.UNCERTAINTY: "Unverified statement — {subject}: {predicate} = {value}.",
        ResponseSegmentKind.SUGGESTION: "Suggestion — {subject}: {predicate} = {value}.",
    },
}


def _format_value(value: ResponseScalar, language: ResponseLanguage) -> str:
    if value is None:
        return "nincs adat" if language is ResponseLanguage.HUNGARIAN else "no data"
    if type(value) is bool:
        if language is ResponseLanguage.HUNGARIAN:
            return "igen" if value else "nem"
        return "yes" if value else "no"
    return str(value)


def _validate_scalar(value: object) -> None:
    if value is not None and type(value) not in (str, int, float, bool):
        raise ValueError("Response composition accepts scalar payload values only.")
    if isinstance(value, str) and (not value.strip() or len(value) > 500):
        raise ValueError("Response text values must contain at most 500 characters.")
