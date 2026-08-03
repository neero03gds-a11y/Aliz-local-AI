from datetime import datetime, timedelta, timezone

from Core.Identity.fresh_authentication import (
    FreshAuthenticationEvidenceService,
    FreshAuthenticationEvidenceStatus,
    FreshAuthenticationRequestService,
    FreshPlatformAuthenticationEvidence,
)


def test_fresh_evidence_is_opaque_short_lived_and_expires() -> None:
    issued = datetime(2026, 7, 28, tzinfo=timezone.utc)
    evidence = FreshPlatformAuthenticationEvidence("macos", "opaque-owner", "opaque-event", issued, FreshAuthenticationEvidenceService.bounded_lifetime(issued_at=issued))
    service = FreshAuthenticationEvidenceService()

    assert service.inspect(evidence, now=issued) is FreshAuthenticationEvidenceStatus.CURRENT
    assert service.inspect(evidence, now=issued + timedelta(minutes=6)) is FreshAuthenticationEvidenceStatus.EXPIRED


def test_fresh_authentication_request_binds_evidence_to_one_owner_and_operation() -> None:
    now = datetime.now(timezone.utc)
    service = FreshAuthenticationRequestService(ttl=timedelta(seconds=60))
    request = service.prepare(
        platform_id="macos",
        subject_id="owner",
        operation_id="decision-1",
        purpose="high_risk_operation_confirmation",
        now=now,
    )
    assert service.is_pending(request, now=now) is True
    evidence = FreshPlatformAuthenticationEvidence(
        "macos", "owner", "event-1", now, now + timedelta(seconds=30), "decision-1", request.challenge_id
    )

    assert service.validate_evidence(evidence, operation_id="decision-1", subject_id="owner", now=now)
    assert not service.validate_evidence(evidence, operation_id="decision-2", subject_id="owner", now=now)
