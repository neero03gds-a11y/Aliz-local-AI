"""Core-owned lifecycle model for a future continuous voice conversation."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from uuid import uuid4


class VoiceSessionState(StrEnum):
    PREPARED = "prepared"
    ACTIVE = "active"
    PAUSED = "paused"
    STOPPED = "stopped"
    EXPIRED = "expired"


@dataclass(frozen=True, slots=True)
class VoiceConversationSession:
    """Lifecycle only: it holds no audio stream, transcript or speaker data."""

    session_id: str
    state: VoiceSessionState
    created_at: datetime
    expires_at: datetime
    updated_at: datetime

    def __post_init__(self) -> None:
        if self.created_at.tzinfo is None or self.updated_at.tzinfo is None or self.expires_at.tzinfo is None:
            raise ValueError("Voice sessions require timezone-aware timestamps.")
        if self.expires_at <= self.created_at:
            raise ValueError("Voice sessions require a future expiration.")


class VoiceConversationSessionService:
    """Create explicit, bounded sessions; nothing can listen while not active."""

    def create(self, *, now: datetime | None = None, duration_seconds: int = 300) -> VoiceConversationSession:
        current = now or datetime.now(timezone.utc)
        if current.tzinfo is None or not 30 <= duration_seconds <= 3600:
            raise ValueError("Voice session duration must be between 30 seconds and one hour.")
        return VoiceConversationSession(str(uuid4()), VoiceSessionState.PREPARED, current, current + timedelta(seconds=duration_seconds), current)

    def transition(self, session: VoiceConversationSession, target: VoiceSessionState, *, now: datetime | None = None) -> VoiceConversationSession:
        current = now or datetime.now(timezone.utc)
        if current >= session.expires_at and session.state is not VoiceSessionState.STOPPED:
            return VoiceConversationSession(session.session_id, VoiceSessionState.EXPIRED, session.created_at, session.expires_at, current)
        allowed = {
            VoiceSessionState.PREPARED: {VoiceSessionState.ACTIVE, VoiceSessionState.STOPPED},
            VoiceSessionState.ACTIVE: {VoiceSessionState.PAUSED, VoiceSessionState.STOPPED},
            VoiceSessionState.PAUSED: {VoiceSessionState.ACTIVE, VoiceSessionState.STOPPED},
            VoiceSessionState.STOPPED: set(),
            VoiceSessionState.EXPIRED: set(),
        }
        if target not in allowed[session.state]:
            raise ValueError(f"Cannot transition voice session from {session.state.value} to {target.value}.")
        return VoiceConversationSession(session.session_id, target, session.created_at, session.expires_at, current)

    def refresh(self, session: VoiceConversationSession, *, now: datetime | None = None) -> VoiceConversationSession:
        """Observe expiry without granting a lifecycle transition."""
        current = now or datetime.now(timezone.utc)
        if current.tzinfo is None:
            raise ValueError("Voice session refresh requires a timezone-aware timestamp.")
        if current >= session.expires_at and session.state not in {VoiceSessionState.STOPPED, VoiceSessionState.EXPIRED}:
            return VoiceConversationSession(session.session_id, VoiceSessionState.EXPIRED, session.created_at, session.expires_at, current)
        return session
