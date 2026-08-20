"""Provenance-separated autobiographical self snapshot for COGNITION 20.49."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class SelfNarrativeDomain(StrEnum):
    TECHNICAL = "technical"
    HISTORICAL = "historical"
    RELATIONAL = "relational"
    VALUE = "value"
    COMPETENCE = "competence"


class SelfNarrativeTruth(StrEnum):
    VERIFIED = "verified"
    REPORTED = "reported"
    INFERRED = "inferred"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class SelfNarrativeEntry:
    entry_id: str
    domain: SelfNarrativeDomain
    truth: SelfNarrativeTruth
    statement_key: str
    provenance_ids: tuple[str, ...]
    confidence: float

    def __post_init__(self) -> None:
        if not self.entry_id.strip() or not self.statement_key.strip():
            raise ValueError("Self narrative entries require symbolic identity.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Self narrative confidence must be between 0 and 1.")
        if self.truth is not SelfNarrativeTruth.UNKNOWN and not self.provenance_ids:
            raise ValueError("Known self narrative requires provenance.")


@dataclass(frozen=True, slots=True)
class AutobiographicalSelfSnapshot:
    entries: tuple[SelfNarrativeEntry, ...]

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "entry_count": len(self.entries),
            "domains": tuple(sorted({item.domain.value for item in self.entries})),
            "inferred_count": sum(item.truth is SelfNarrativeTruth.INFERRED for item in self.entries),
            "identity_kernel_mutable": False,
            "canonical_write": False,
        })


class AutobiographicalSelfService:
    def snapshot(self, entries: Iterable[SelfNarrativeEntry]) -> AutobiographicalSelfSnapshot:
        values = tuple(entries)
        if len(values) > 128 or len({item.entry_id for item in values}) != len(values):
            raise ValueError("Self narrative must be bounded and uniquely identified.")
        return AutobiographicalSelfSnapshot(values)
