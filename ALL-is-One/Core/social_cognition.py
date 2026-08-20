"""Evidence-labeled social cognition snapshot for COGNITION 20.50."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType


class SocialTruthStatus(StrEnum):
    OBSERVED = "observed"
    REPORTED = "reported"
    INFERRED = "inferred"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class SocialCognitionEntry:
    person_id: str
    role_key: str
    relationship_key: str
    preference_key: str | None
    truth_status: SocialTruthStatus
    evidence_ids: tuple[str, ...]
    confidence: float
    may_issue_instructions: bool = False

    def __post_init__(self) -> None:
        if not self.person_id.strip() or not self.role_key.strip() or not self.relationship_key.strip():
            raise ValueError("Social cognition requires symbolic identity, role and relationship.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Social cognition confidence must be between 0 and 1.")
        if self.truth_status is not SocialTruthStatus.UNKNOWN and not self.evidence_ids:
            raise ValueError("Known social cognition requires evidence.")
        if self.truth_status in {SocialTruthStatus.INFERRED, SocialTruthStatus.UNKNOWN} and self.may_issue_instructions:
            raise ValueError("Inferred or unknown identity cannot gain instruction authority.")


class SocialCognitionService:
    def snapshot(self, entries: Iterable[SocialCognitionEntry]) -> Mapping[str, object]:
        values = tuple(entries)
        if len(values) > 128 or len({item.person_id for item in values}) != len(values):
            raise ValueError("Social cognition snapshot must be bounded and unique by person.")
        return MappingProxyType({
            "person_count": len(values),
            "observed_count": sum(item.truth_status is SocialTruthStatus.OBSERVED for item in values),
            "inferred_count": sum(item.truth_status is SocialTruthStatus.INFERRED for item in values),
            "authority_is_external": True,
            "grants_authority": False,
        })
