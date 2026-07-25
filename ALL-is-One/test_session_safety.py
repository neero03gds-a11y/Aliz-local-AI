from __future__ import annotations

from Core.session_safety import SessionSafetyService, SessionSafetyState
from Platform.event import EventCategory, PlatformEvent


def _event(kind: str) -> PlatformEvent:
    return PlatformEvent(source="test.platform", category=EventCategory.HARDWARE, type=kind)


def test_session_safety_tracks_only_declared_platform_signals() -> None:
    service = SessionSafetyService()
    assert service.snapshot.state is SessionSafetyState.UNKNOWN

    unchanged = service.observe(_event("network.path_changed"))
    assert unchanged.state is SessionSafetyState.UNKNOWN

    assert service.observe(_event("session.locked")).state is SessionSafetyState.RESTRICTED
    assert service.observe(_event("session.unlocked")).state is SessionSafetyState.ACTIVE
    assert service.observe(_event("hardware.system_will_sleep")).state is SessionSafetyState.RESTRICTED
    assert service.observe(_event("hardware.system_did_wake")).state is SessionSafetyState.UNKNOWN


def test_session_safety_never_claims_identity_or_credential_data() -> None:
    snapshot = SessionSafetyService().observe(_event("session.unlocked"))
    assert snapshot.state is SessionSafetyState.ACTIVE
    assert not hasattr(snapshot, "identity_id")
    assert not hasattr(snapshot, "credential")


def test_session_safety_can_soft_restrict_and_resume() -> None:
    service = SessionSafetyService()
    assert service.restrict("test.ui").state is SessionSafetyState.RESTRICTED
    assert service.resume("test.ui").state is SessionSafetyState.ACTIVE
