"""Immutable Language-domain contracts.

The scaffold preserves input identity, modality and provenance.  It deliberately
does not pretend to understand semantics, resolve targets or authorise actions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


class InputModality(StrEnum):
    TEXT = "text"
    DICTATION = "dictation"
    VOICE_TRANSCRIPT = "voice_transcript"

    @classmethod
    def from_communication_mode(cls, value: str) -> "InputModality":
        try:
            return {
                "write": cls.TEXT,
                "dictate": cls.DICTATION,
                "conversation": cls.VOICE_TRANSCRIPT,
            }[value]
        except KeyError as error:
            raise ValueError(f"Unsupported communication mode: {value!r}.") from error


class InputFinality(StrEnum):
    NOT_APPLICABLE = 'not_applicable'
    UNKNOWN = 'unknown'
    PARTIAL = 'partial'
    FINAL = 'final'


class StructuredMeaningStatus(StrEnum):
    NOT_INTERPRETED = "not_interpreted"


class ResponsePlanStatus(StrEnum):
    SURFACE_PASSTHROUGH = "surface_passthrough"


class MeaningDiffStatus(StrEnum):
    NOT_EVALUATED = "not_evaluated"


@dataclass(frozen=True, slots=True)
class StructuredLanguageInput:
    """One transient user input envelope; the domain never retains its text."""

    request_id: str
    source: str
    modality: InputModality
    text: str
    conversation_id: str | None = None
    input_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    requested_at: datetime | None = None
    finality: InputFinality | None = None

    def __post_init__(self) -> None:
        if not self.request_id.strip() or not self.source.strip() or not self.text.strip() or not self.input_id.strip():
            raise ValueError("Language input requires request, source and non-empty text.")
        if not isinstance(self.modality, InputModality):
            raise ValueError("Language input requires a declared modality.")
        if self.finality is not None and not isinstance(self.finality, InputFinality):
            raise ValueError('Typed input finality required.')
        if self.modality is InputModality.TEXT and self.finality not in (None, InputFinality.NOT_APPLICABLE):
            raise ValueError('Text input does not have ASR finality.')
        if self.modality is not InputModality.TEXT and self.finality is InputFinality.NOT_APPLICABLE:
            raise ValueError('Speech input requires unknown/partial/final status.')
        if self.created_at.tzinfo is None:
            raise ValueError("Language input time must be timezone-aware.")
        if self.requested_at is not None and self.requested_at.tzinfo is None:
            raise ValueError("Original request time must be timezone-aware.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "input_id": self.input_id,
                "request_id": self.request_id,
                "source": self.source,
                "modality": self.modality.value,
                "conversation_bound": self.conversation_id is not None,
                "character_count": len(self.text),
                "requested_at": self.requested_at.isoformat() if self.requested_at else None,
                "transcript_finality": self.finality.value if self.finality is not None else ("not_applicable" if self.modality is InputModality.TEXT else "unknown"),
                "asr_verified": False,
                "retained": False,
            }
        )


@dataclass(frozen=True, slots=True)
class StructuredMeaning:
    """Truthful scaffold result with no inferred intent, target or authority."""

    input_id: str
    status: StructuredMeaningStatus = StructuredMeaningStatus.NOT_INTERPRETED
    claims: tuple[object, ...] = ()
    unresolved: bool = True
    actionable: bool = False
    canonical: bool = False

    def __post_init__(self) -> None:
        if not self.input_id.strip():
            raise ValueError("Structured meaning requires its source input id.")
        if self.status is not StructuredMeaningStatus.NOT_INTERPRETED:
            raise ValueError("The passive Language scaffold cannot claim interpretation.")
        object.__setattr__(self, "claims", tuple(self.claims))
        if self.claims or self.unresolved is not True or self.actionable is not False or self.canonical is not False:
            raise ValueError("The passive Language scaffold cannot claim interpreted authority.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "status": self.status.value,
                "claim_count": 0,
                "unresolved": self.unresolved,
                "actionable": self.actionable,
                "canonical": self.canonical,
            }
        )


@dataclass(frozen=True, slots=True)
class LanguagePreparation:
    input: StructuredLanguageInput
    meaning: StructuredMeaning

    def __post_init__(self) -> None:
        if self.meaning.input_id != self.input.input_id:
            raise ValueError("Structured meaning must remain bound to its source input.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {"input": dict(self.input.diagnostic()), "meaning": dict(self.meaning.diagnostic())}
        )


@dataclass(frozen=True, slots=True)
class ResponsePlan:
    """One transient presentation plan, not a decision or execution receipt."""

    request_id: str
    text: str
    origin: str
    status: ResponsePlanStatus = ResponsePlanStatus.SURFACE_PASSTHROUGH
    plan_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not self.request_id.strip() or not self.text.strip() or not self.origin.strip() or not self.plan_id.strip():
            raise ValueError("Response plans require request, text and origin.")
        if self.status is not ResponsePlanStatus.SURFACE_PASSTHROUGH:
            raise ValueError("The passive Language scaffold supports passthrough only.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "plan_id": self.plan_id,
                "request_id": self.request_id,
                "origin": self.origin,
                "status": self.status.value,
                "character_count": len(self.text),
                "retained": False,
                "authoritative": False,
                "delivery_status": "not_tracked",
            }
        )


@dataclass(frozen=True, slots=True)
class MeaningDiff:
    plan_id: str
    status: MeaningDiffStatus = MeaningDiffStatus.NOT_EVALUATED
    differences: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "differences", tuple(self.differences))
        if not self.plan_id.strip() or self.differences:
            raise ValueError("The passive Language scaffold cannot claim semantic equivalence.")
        if self.status is not MeaningDiffStatus.NOT_EVALUATED:
            raise ValueError("The passive Language scaffold cannot claim semantic evaluation.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {"status": self.status.value, "difference_count": 0, "verified": False}
        )
