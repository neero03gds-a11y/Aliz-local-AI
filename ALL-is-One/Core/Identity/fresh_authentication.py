"""Platform-neutral, non-secret evidence contract for future high-risk confirmation."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import StrEnum


class FreshAuthenticationEvidenceStatus(StrEnum):
    CURRENT = "current"
    EXPIRED = "expired"
    INVALID = "invalid"


@dataclass(frozen=True, slots=True)
class FreshPlatformAuthenticationEvidence:
    """An opaque result of a future native authentication event.

    It intentionally stores neither password, biometric template, biometric
    result detail nor an operating-system token.
    """

    platform_id: str
    subject_id: str
    evidence_id: str
    issued_at: datetime
    expires_at: datetime

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.platform_id, self.subject_id, self.evidence_id)):
            raise ValueError("Fresh authentication evidence requires opaque platform, subject and evidence identifiers.")
        if self.issued_at.tzinfo is None or self.expires_at.tzinfo is None or self.expires_at <= self.issued_at:
            raise ValueError("Fresh authentication evidence requires an ordered timezone-aware lifetime.")


class FreshAuthenticationEvidenceService:
    """Validate only lifetime and shape; native collection remains a Platform concern."""

    def inspect(self, evidence: FreshPlatformAuthenticationEvidence, *, now: datetime | None = None) -> FreshAuthenticationEvidenceStatus:
        current = now or datetime.now(timezone.utc)
        if current.tzinfo is None:
            raise ValueError("Fresh authentication inspection requires a timezone-aware timestamp.")
        return FreshAuthenticationEvidenceStatus.CURRENT if current <= evidence.expires_at else FreshAuthenticationEvidenceStatus.EXPIRED

    @staticmethod
    def bounded_lifetime(*, issued_at: datetime, seconds: int = 300) -> datetime:
        if issued_at.tzinfo is None or not 1 <= seconds <= 900:
            raise ValueError("Fresh evidence lifetime must be between one second and fifteen minutes.")
        return issued_at + timedelta(seconds=seconds)
