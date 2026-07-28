from datetime import datetime, timedelta, timezone

from Core.Identity.fresh_authentication import FreshAuthenticationEvidenceService, FreshAuthenticationEvidenceStatus, FreshPlatformAuthenticationEvidence


def test_fresh_evidence_is_opaque_short_lived_and_expires() -> None:
    issued = datetime(2026, 7, 28, tzinfo=timezone.utc)
    evidence = FreshPlatformAuthenticationEvidence("macos", "opaque-owner", "opaque-event", issued, FreshAuthenticationEvidenceService.bounded_lifetime(issued_at=issued))
    service = FreshAuthenticationEvidenceService()

    assert service.inspect(evidence, now=issued) is FreshAuthenticationEvidenceStatus.CURRENT
    assert service.inspect(evidence, now=issued + timedelta(minutes=6)) is FreshAuthenticationEvidenceStatus.EXPIRED
