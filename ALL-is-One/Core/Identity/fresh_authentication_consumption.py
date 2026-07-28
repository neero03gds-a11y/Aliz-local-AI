"""One-use binding of opaque fresh-authentication evidence to a high-risk request."""

from __future__ import annotations

from enum import StrEnum

from Core.Identity.fresh_authentication import FreshAuthenticationEvidenceService, FreshAuthenticationEvidenceStatus, FreshPlatformAuthenticationEvidence


class EvidenceConsumptionStatus(StrEnum):
    ACCEPTED = "accepted"
    EXPIRED = "expired"
    SUBJECT_MISMATCH = "subject_mismatch"
    ALREADY_CONSUMED = "already_consumed"


class FreshAuthenticationEvidenceConsumptionService:
    """Session-local one-use tracker; it never performs native authentication."""

    def __init__(self) -> None:
        self._consumed: set[str] = set()
        self._inspector = FreshAuthenticationEvidenceService()

    def consume(self, evidence: FreshPlatformAuthenticationEvidence, *, expected_platform: str, expected_subject: str) -> EvidenceConsumptionStatus:
        if evidence.evidence_id in self._consumed:
            return EvidenceConsumptionStatus.ALREADY_CONSUMED
        if evidence.platform_id != expected_platform or evidence.subject_id != expected_subject:
            return EvidenceConsumptionStatus.SUBJECT_MISMATCH
        if self._inspector.inspect(evidence) is not FreshAuthenticationEvidenceStatus.CURRENT:
            return EvidenceConsumptionStatus.EXPIRED
        self._consumed.add(evidence.evidence_id)
        return EvidenceConsumptionStatus.ACCEPTED

    def clear(self) -> None:
        """Discard session-local consumption markers when the Core stops."""
        self._consumed.clear()
