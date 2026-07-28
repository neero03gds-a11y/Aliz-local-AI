from datetime import datetime, timedelta, timezone

from Core.Identity.fresh_authentication import FreshPlatformAuthenticationEvidence
from Core.Identity.fresh_authentication_consumption import EvidenceConsumptionStatus, FreshAuthenticationEvidenceConsumptionService


def test_fresh_evidence_is_bound_to_one_subject_and_consumed_once() -> None:
    now = datetime.now(timezone.utc)
    evidence = FreshPlatformAuthenticationEvidence("macos", "owner", "event-1", now, now + timedelta(minutes=5))
    service = FreshAuthenticationEvidenceConsumptionService()
    assert service.consume(evidence, expected_platform="macos", expected_subject="other") is EvidenceConsumptionStatus.SUBJECT_MISMATCH
    assert service.consume(evidence, expected_platform="macos", expected_subject="owner") is EvidenceConsumptionStatus.ACCEPTED
    assert service.consume(evidence, expected_platform="macos", expected_subject="owner") is EvidenceConsumptionStatus.ALREADY_CONSUMED
