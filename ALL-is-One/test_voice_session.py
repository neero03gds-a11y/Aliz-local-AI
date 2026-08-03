from datetime import datetime, timedelta, timezone

import pytest

from Core.voice_session import VoiceConversationSessionService, VoiceSessionState


def test_voice_session_is_explicit_bounded_and_stoppable() -> None:
    now = datetime(2026, 7, 28, tzinfo=timezone.utc)
    service = VoiceConversationSessionService()
    session = service.create(now=now, duration_seconds=60)
    active = service.transition(session, VoiceSessionState.ACTIVE, now=now)
    paused = service.transition(active, VoiceSessionState.PAUSED, now=now + timedelta(seconds=5))
    assert service.transition(paused, VoiceSessionState.STOPPED, now=now + timedelta(seconds=6)).state is VoiceSessionState.STOPPED


def test_expired_or_stopped_session_cannot_restart() -> None:
    now = datetime(2026, 7, 28, tzinfo=timezone.utc)
    service = VoiceConversationSessionService()
    session = service.create(now=now, duration_seconds=30)
    expired = service.transition(session, VoiceSessionState.ACTIVE, now=now + timedelta(seconds=31))
    assert expired.state is VoiceSessionState.EXPIRED
    assert service.transition(expired, VoiceSessionState.ACTIVE, now=now + timedelta(seconds=32)).state is VoiceSessionState.EXPIRED


def test_refresh_expires_without_starting_or_resuming_audio() -> None:
    now = datetime(2026, 7, 28, tzinfo=timezone.utc)
    service = VoiceConversationSessionService()
    session = service.create(now=now, duration_seconds=30)
    assert service.refresh(session, now=now + timedelta(seconds=31)).state is VoiceSessionState.EXPIRED
