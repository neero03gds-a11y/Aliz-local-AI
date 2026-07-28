"""Short-lived, decision-bound confirmation prompts for high-risk actions.

The service does not authenticate a person or retain a confirmation history.
It merely gives an Interaction surface the exact question and short time window
that must be paired with fresh native platform authentication before one high
risk action can be authorised.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from uuid import uuid4

from Core.decision import CoreDecision, PolicyLevel


class HighRiskConfirmationStatus(StrEnum):
    READY = "ready"
    NOT_HIGH_RISK = "not_high_risk"
    NOT_FOUND = "not_found"
    EXPIRED = "expired"
    MISMATCH = "mismatch"


@dataclass(frozen=True, slots=True)
class HighRiskConfirmationRequest:
    id: str
    decision_id: str
    prompt: str
    issued_at: datetime
    expires_at: datetime


@dataclass(frozen=True, slots=True)
class HighRiskConfirmationResult:
    status: HighRiskConfirmationStatus
    reason: str
    request: HighRiskConfirmationRequest | None = None


class HighRiskConfirmationService:
    """Keep per-decision, short-lived confirmation prompts only in memory."""

    DEFAULT_TTL = timedelta(minutes=2)

    def __init__(self, *, ttl: timedelta | None = None) -> None:
        self._ttl = self._validated_ttl(ttl or self.DEFAULT_TTL)
        self._requests: dict[str, HighRiskConfirmationRequest] = {}

    @staticmethod
    def _validated_ttl(ttl: timedelta) -> timedelta:
        if ttl < timedelta(seconds=30) or ttl > timedelta(minutes=15):
            raise ValueError("High-risk confirmation lifetime must be between 30 seconds and 15 minutes.")
        return ttl

    def configure_ttl(self, ttl: timedelta) -> None:
        """Apply an owner-saved window and invalidate pending prompts."""
        self._ttl = self._validated_ttl(ttl)
        self.clear()

    def prepare(self, decision: CoreDecision, *, now: datetime | None = None) -> HighRiskConfirmationResult:
        requirements = decision.policy_requirements
        if requirements is None or requirements.level is not PolicyLevel.HIGH:
            return HighRiskConfirmationResult(
                HighRiskConfirmationStatus.NOT_HIGH_RISK,
                "Only a registered high-risk operation receives this confirmation prompt.",
            )
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("High-risk confirmation time must be timezone-aware.")
        request = HighRiskConfirmationRequest(
            str(uuid4()),
            decision.id,
            "Biztos ezt szeretnéd végrehajtani? A megerősítés után rövid ideig érvényes, friss rendszerhitelesítés szükséges.",
            moment,
            moment + self._ttl,
        )
        self._requests[request.id] = request
        return HighRiskConfirmationResult(
            HighRiskConfirmationStatus.READY,
            "A high-risk művelethez külön megerősítés és friss platformhitelesítés szükséges.",
            request,
        )

    def validate(self, confirmation_id: str, decision_id: str, *, now: datetime | None = None) -> HighRiskConfirmationResult:
        request = self._requests.get(confirmation_id)
        if request is None:
            return HighRiskConfirmationResult(HighRiskConfirmationStatus.NOT_FOUND, "Nincs ilyen high-risk megerősítési kérés.")
        if request.decision_id != decision_id:
            return HighRiskConfirmationResult(HighRiskConfirmationStatus.MISMATCH, "A megerősítés más művelethez tartozik.")
        moment = now or datetime.now(timezone.utc)
        if moment >= request.expires_at:
            return HighRiskConfirmationResult(HighRiskConfirmationStatus.EXPIRED, "A high-risk megerősítési időablak lejárt.", request)
        return HighRiskConfirmationResult(HighRiskConfirmationStatus.READY, "A high-risk megerősítés jelenleg érvényes.", request)

    def clear(self) -> None:
        self._requests.clear()
