from datetime import datetime, timedelta, timezone

from Core.Identity.fresh_authentication import (
    FreshAuthenticationRequestService, FreshPlatformAuthenticationEvidence,
)
from Core.Identity.fresh_authentication_consumption import (
    EvidenceConsumptionStatus, FreshAuthenticationEvidenceConsumptionService,
)
from Platform.event import EventCategory, PlatformEvent
from Platform.Windows.adapter import WindowsAdapter
from Platform.Windows.fresh_authentication_discovery import WindowsFreshAuthenticationDiscovery
from Platform.Windows.fresh_authentication import WindowsFreshAuthentication
from Core.Identity.fresh_authentication import FreshPlatformAuthenticationRequest
import pytest


def test_windows_readiness_discovery_is_content_free_and_never_opens_ui() -> None:
    result = WindowsFreshAuthenticationDiscovery(
        probe=lambda: True, platform_name="Windows"
    ).discover()
    assert result["readiness"] == "ready"
    assert result["authenticator_present"] is True
    assert result["status"] == "discovered_only"
    assert result["execution_enabled"] is False
    assert result["can_request_confirmation"] is False
    assert result["native_ui_started"] is False
    assert result["reads_credential_data"] is False
    assert result["reads_password"] is False
    assert result["reads_account_data"] is False
    assert result["reads_biometric_data"] is False
    assert set(result) == {
        "platform_id", "authenticator", "authenticator_present", "readiness", "status",
        "execution_enabled", "native_source", "can_request_confirmation",
        "native_ui_started", "reads_credential_data", "reads_password",
        "reads_account_data", "reads_biometric_data", "reason",
    }


def test_windows_readiness_reports_unavailable_error_and_platform_guard() -> None:
    unavailable = WindowsFreshAuthenticationDiscovery(
        probe=lambda: False, platform_name="Windows"
    ).discover()
    assert unavailable["readiness"] == "unavailable"
    error = WindowsFreshAuthenticationDiscovery(
        probe=lambda: (_ for _ in ()).throw(OSError()), platform_name="Windows"
    ).discover()
    assert error["readiness"] == "error"
    guarded = WindowsFreshAuthenticationDiscovery(
        probe=lambda: True, platform_name="Darwin"
    ).discover()
    assert guarded["readiness"] == "unsupported"
    assert guarded["execution_enabled"] is False
    assert guarded["can_request_confirmation"] is False


def test_ready_authenticator_without_reviewed_bridge_is_not_executable() -> None:
    discovery = WindowsFreshAuthenticationDiscovery(
        probe=lambda: True, platform_name="Windows"
    ).discover()
    assert discovery["authenticator_present"] is True
    assert discovery["readiness"] == "ready"
    assert discovery["status"] == "discovered_only"
    assert discovery["execution_enabled"] is False
    assert discovery["can_request_confirmation"] is False
    with pytest.raises(RuntimeError, match="consent bridge is not yet available"):
        WindowsFreshAuthentication(platform_name="Windows").authenticate(_request())


def test_fresh_evidence_is_short_lived_operation_subject_and_challenge_bound() -> None:
    now = datetime.now(timezone.utc)
    requests = FreshAuthenticationRequestService(ttl=timedelta(seconds=60))
    request = requests.prepare(
        platform_id="windows", subject_id="owner-Ő", operation_id="operation-Á",
        purpose="magas kockázatú művelet", now=now,
    )
    evidence = FreshPlatformAuthenticationEvidence(
        "windows", "owner-Ő", "opaque-event", now, now + timedelta(seconds=30),
        "operation-Á", request.challenge_id,
    )
    assert requests.validate_evidence(
        evidence, operation_id="operation-Á", subject_id="owner-Ő", now=now
    )
    assert not requests.validate_evidence(
        evidence, operation_id="másik", subject_id="owner-Ő", now=now
    )
    assert not requests.validate_evidence(
        evidence, operation_id="operation-Á", subject_id="másik", now=now
    )
    assert not requests.validate_evidence(
        evidence, operation_id="operation-Á", subject_id="owner-Ő",
        now=now + timedelta(seconds=61),
    )
    wrong_challenge = FreshPlatformAuthenticationEvidence(
        "windows", "owner-Ő", "opaque-wrong-challenge", now,
        now + timedelta(seconds=30), "operation-Á", "másik-challenge",
    )
    assert not requests.validate_evidence(
        wrong_challenge, operation_id="operation-Á", subject_id="owner-Ő", now=now
    )
    consumption = FreshAuthenticationEvidenceConsumptionService()
    assert consumption.consume(
        evidence, expected_platform="windows", expected_subject="owner-Ő"
    ) is EvidenceConsumptionStatus.ACCEPTED
    assert consumption.consume(
        evidence, expected_platform="windows", expected_subject="owner-Ő"
    ) is EvidenceConsumptionStatus.ALREADY_CONSUMED


def test_windows_adapter_replays_only_latest_content_free_session_boundary() -> None:
    adapter = object.__new__(WindowsAdapter)
    from Platform.event_bus import EventBus
    from threading import RLock
    adapter._events = EventBus()
    adapter._session_event_lock = RLock()
    adapter._latest_session_event = None
    event = PlatformEvent(
        source="windows.WTSSESSION_CHANGE", category=EventCategory.SESSION,
        type="session.locked", metadata={"scope": "read_only", "monitor": "session"},
    )
    adapter._receive_monitor_event(event)
    received = []
    adapter.subscribe_events(received.append)
    assert received == [event]
    assert "username" not in repr(event).casefold()
    assert "credential" not in repr(event).casefold()


def _request(*, platform_id: str = "windows", expired: bool = False):
    now = datetime.now(timezone.utc)
    return FreshPlatformAuthenticationRequest(
        "challenge-Á", platform_id, "owner-Ő", "operation-Ű",
        "magas kockázatú művelet", now - timedelta(minutes=2) if expired else now,
        now - timedelta(seconds=1) if expired else now + timedelta(minutes=2),
    )


def test_verified_yes_no_result_becomes_short_lived_opaque_evidence() -> None:
    reasons = []
    evidence = WindowsFreshAuthentication(
        verifier=lambda reason: reasons.append(reason) is None,
        platform_name="Windows", evidence_seconds=30,
    ).authenticate(_request())
    assert evidence.platform_id == "windows"
    assert evidence.subject_id == "owner-Ő"
    assert evidence.operation_id == "operation-Ű"
    assert evidence.challenge_id == "challenge-Á"
    assert evidence.expires_at <= evidence.issued_at + timedelta(seconds=30)
    assert "magas kockázatú" in reasons[0]


@pytest.mark.parametrize("service,auth_request,error", [
    (WindowsFreshAuthentication(verifier=lambda _: False, platform_name="Windows"), _request(), PermissionError),
    (WindowsFreshAuthentication(verifier=lambda _: True, platform_name="Windows"), _request(expired=True), PermissionError),
    (WindowsFreshAuthentication(verifier=lambda _: True, platform_name="Windows"), _request(platform_id="macos"), ValueError),
    (WindowsFreshAuthentication(verifier=lambda _: True, platform_name="Darwin"), _request(), RuntimeError),
    (WindowsFreshAuthentication(platform_name="Windows"), _request(), RuntimeError),
])
def test_denied_stale_mismatched_platformguard_and_unavailable_outcomes(service, auth_request, error) -> None:
    with pytest.raises(error):
        service.authenticate(auth_request)
