"""Non-persistent Core interpretation of platform session safety signals."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum

from Platform.event import PlatformEvent


class SessionSafetyState(StrEnum):
    """What the Core can truthfully claim about the current local session."""

    UNKNOWN = "unknown"
    ACTIVE = "active"
    RESTRICTED = "restricted"


@dataclass(frozen=True, slots=True)
class SessionSafetySnapshot:
    """Evidence-labelled, non-personal local session state."""

    state: SessionSafetyState
    source: str
    observed_at: datetime
    reason: str


class SessionSafetyService:
    """Restrict ALL-is-One after platform lock or sleep without authenticating a person.

    The Platform owns native detection.  This service only translates the stable
    platform-neutral events into a Core safety boundary and deliberately keeps
    no credential, biometric or persistent user data.
    """

    def __init__(self) -> None:
        self._snapshot = SessionSafetySnapshot(
            SessionSafetyState.UNKNOWN,
            "session_safety_service",
            datetime.now(timezone.utc),
            "No verified platform session signal has been received.",
        )

    @property
    def snapshot(self) -> SessionSafetySnapshot:
        return self._snapshot

    def observe(self, event: PlatformEvent) -> SessionSafetySnapshot:
        """Consume only declared platform session or sleep/wake signals."""
        transitions = {
            "session.locked": (SessionSafetyState.RESTRICTED, "The platform session is locked."),
            "hardware.system_will_sleep": (SessionSafetyState.RESTRICTED, "The platform is entering sleep."),
            "session.unlocked": (SessionSafetyState.ACTIVE, "The platform session is unlocked."),
            "hardware.system_did_wake": (SessionSafetyState.UNKNOWN, "The platform woke; unlock state is not yet verified."),
        }
        transition = transitions.get(event.type)
        if transition is None:
            return self._snapshot
        state, reason = transition
        self._snapshot = SessionSafetySnapshot(state, event.source, event.timestamp, reason)
        return self._snapshot

    def restrict(self, source: str) -> SessionSafetySnapshot:
        if not source.strip():
            raise ValueError("Session restriction requires a source.")
        self._snapshot = SessionSafetySnapshot(SessionSafetyState.RESTRICTED, source, datetime.now(timezone.utc), "The user suspended the ALL-is-One session.")
        return self._snapshot

    def resume(self, source: str) -> SessionSafetySnapshot:
        if not source.strip():
            raise ValueError("Session resumption requires a source.")
        self._snapshot = SessionSafetySnapshot(SessionSafetyState.ACTIVE, source, datetime.now(timezone.utc), "The user explicitly resumed the ALL-is-One session.")
        return self._snapshot
