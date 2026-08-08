"""Platform-neutral, non-secret evidence contract for future high-risk confirmation."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from uuid import uuid4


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
    operation_id: str | None = None
    challenge_id: str | None = None

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.platform_id, self.subject_id, self.evidence_id)):
            raise ValueError("Fresh authentication evidence requires opaque platform, subject and evidence identifiers.")
        if self.operation_id is not None and not self.operation_id.strip():
            raise ValueError("An authentication operation binding must be non-empty when supplied.")
        if self.challenge_id is not None and not self.challenge_id.strip():
            raise ValueError("An authentication challenge binding must be non-empty when supplied.")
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
        if issued_at.tzinfo is None or not 1 <= seconds <= 30 * 24 * 60 * 60:
            raise ValueError("Fresh evidence lifetime must be between one second and thirty days.")
        return issued_at + timedelta(seconds=seconds)


@dataclass(frozen=True, slots=True)
class FreshPlatformAuthenticationRequest:
    """One opaque Platform request, bound to exactly one Core operation."""

    challenge_id: str
    platform_id: str
    subject_id: str
    operation_id: str
    purpose: str
    issued_at: datetime
    expires_at: datetime

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (
            self.challenge_id, self.platform_id, self.subject_id, self.operation_id, self.purpose
        )):
            raise ValueError("Fresh authentication requests require non-empty opaque identifiers and purpose.")
        if self.issued_at.tzinfo is None or self.expires_at.tzinfo is None or self.expires_at <= self.issued_at:
            raise ValueError("Fresh authentication requests require an ordered timezone-aware lifetime.")


class FreshAuthenticationRequestService:
    """Issue and validate session-local requests without invoking native UI."""

    DEFAULT_TTL = timedelta(minutes=2)

    def __init__(self, *, ttl: timedelta | None = None) -> None:
        self._ttl = self._validated_ttl(ttl or self.DEFAULT_TTL)
        self._requests: dict[str, FreshPlatformAuthenticationRequest] = {}

    @staticmethod
    def _validated_ttl(ttl: timedelta) -> timedelta:
        if ttl < timedelta(seconds=30) or ttl > timedelta(days=30):
            raise ValueError("Fresh authentication request lifetime must be between 30 seconds and 30 days.")
        return ttl

    def configure_ttl(self, ttl: timedelta) -> None:
        """Apply an owner-saved window and invalidate pending challenges."""
        self._ttl = self._validated_ttl(ttl)
        self.clear()

    def prepare(
        self, *, platform_id: str, subject_id: str, operation_id: str, purpose: str,
        now: datetime | None = None,
    ) -> FreshPlatformAuthenticationRequest:
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("Fresh authentication request time must be timezone-aware.")
        request = FreshPlatformAuthenticationRequest(
            str(uuid4()), platform_id, subject_id, operation_id, purpose, moment, moment + self._ttl
        )
        self._requests[request.challenge_id] = request
        return request

    def validate_evidence(
        self, evidence: FreshPlatformAuthenticationEvidence, *, operation_id: str, subject_id: str,
        now: datetime | None = None,
    ) -> bool:
        if evidence.challenge_id is None:
            return False
        request = self._requests.get(evidence.challenge_id)
        moment = now or datetime.now(timezone.utc)
        if request is None or moment >= request.expires_at:
            return False
        return (
            request.operation_id == operation_id
            and request.subject_id == subject_id
            and request.platform_id == evidence.platform_id
            and evidence.operation_id == operation_id
            and evidence.subject_id == subject_id
        )

    def is_pending(
        self,
        request: FreshPlatformAuthenticationRequest,
        *,
        now: datetime | None = None,
    ) -> bool:
        """Confirm that an immutable request is still the exact Core-issued challenge."""
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("Fresh authentication request inspection requires timezone-aware time.")
        stored = self._requests.get(request.challenge_id)
        return stored == request and moment < request.expires_at

    def clear(self) -> None:
        self._requests.clear()
