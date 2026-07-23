"""Ephemeral, Core-owned interaction sessions with explicit AI attribution."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping
from uuid import uuid4

from Core.ai_interaction import AIInteractionRequest, AIInteractionResponse, ContentOrigin

if TYPE_CHECKING:
    from Core.core import Core


class InteractionSessionStatus(StrEnum):
    OPEN = "open"
    CLOSED = "closed"


class InteractionSessionError(RuntimeError):
    """Raised when a caller refers to a non-open local session."""


@dataclass(frozen=True, slots=True)
class InteractionSessionIntroduction:
    """Core-authored, evidence-labelled introduction shown when a session opens."""

    session_id: str
    created_at: datetime
    human_message: str
    diagnostic: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.created_at.tzinfo is None or not self.human_message.strip():
            raise ValueError("Session introductions require a message and timezone-aware time.")
        object.__setattr__(self, "diagnostic", MappingProxyType(dict(self.diagnostic)))


@dataclass(frozen=True, slots=True)
class InteractionSessionTurn:
    """One provider-attributed, non-persistent response to a session message."""

    session_id: str
    user_message: str
    response: AIInteractionResponse
    message_count: int

    def __post_init__(self) -> None:
        if not self.session_id.strip() or not self.user_message.strip() or self.message_count < 0:
            raise ValueError("Session turns require an id, non-empty message and non-negative message count.")

    @property
    def human_message(self) -> str:
        if self.response.content is None:
            return f"AI request failed: {self.response.status.value}."
        return (
            f"[AI-generated via {self.response.provider_id}/{self.response.model}]\n"
            f"{self.response.content}"
        )


@dataclass(frozen=True, slots=True)
class InteractionSessionSummary:
    session_id: str
    status: InteractionSessionStatus
    created_at: datetime
    closed_at: datetime
    message_count: int


@dataclass(slots=True)
class _OpenSession:
    provider_id: str
    model: str
    source: str
    created_at: datetime
    messages: list[tuple[str, str]]


class InteractionSessionService:
    """Own short-lived sessions without becoming a memory or decision service."""

    _MAX_CONTEXT_MESSAGES = 6

    def __init__(self) -> None:
        self._sessions: dict[str, _OpenSession] = {}
        self._lock = RLock()

    def open(self, core: "Core", *, provider_id: str, model: str, source: str) -> InteractionSessionIntroduction:
        if not provider_id.strip() or not model.strip() or not source.strip():
            raise ValueError("Sessions require an explicit provider, model and source.")
        snapshot = core.inspect_self()
        now = datetime.now(timezone.utc)
        session_id = str(uuid4())
        with self._lock:
            self._sessions[session_id] = _OpenSession(provider_id.strip(), model.strip(), source.strip(), now, [])
        integrity = snapshot.integrity.details
        technical_status = str(integrity.get("technical_status", "unknown"))
        trust_status = str(integrity.get("trust_status", "unknown"))
        return InteractionSessionIntroduction(
            session_id,
            now,
            (
                "Az ALL-is-One vagyok. Ez egy ideiglenes, helyi beszélgetési munkamenet: "
                "nem tárolom el automatikusan az üzeneteket. A válaszok megfogalmazásához "
                f"a kijelölt helyi AI providert használhatom ({provider_id}/{model}); "
                "minden ilyen válasz AI-generated jelölést kap."
            ),
            {
                "core_state": snapshot.runtime_state.details["core_state"],
                "integrity": {"technical_status": technical_status, "trust_status": trust_status},
                "provider_id": provider_id,
                "model": model,
                "memory": "not_persisted",
                "session_status": InteractionSessionStatus.OPEN.value,
            },
        )

    def respond(self, core: "Core", session_id: str, user_message: str) -> InteractionSessionTurn:
        if not user_message.strip():
            raise ValueError("Session messages cannot be blank.")
        with self._lock:
            session = self._open_session(session_id)
            history = tuple(session.messages[-self._MAX_CONTEXT_MESSAGES :])
            provider_id, model = session.provider_id, session.model
        response = core.interact_ai(
            AIInteractionRequest(
                provider_id,
                model,
                self._provider_text(history, user_message.strip()),
            )
        )
        with self._lock:
            session = self._open_session(session_id)
            if response.content is not None and response.content_origin is ContentOrigin.AI_GENERATED:
                session.messages.extend((("user", user_message.strip()), ("assistant", response.content)))
                del session.messages[:-self._MAX_CONTEXT_MESSAGES]
            return InteractionSessionTurn(session_id, user_message.strip(), response, len(session.messages))

    def close(self, session_id: str) -> InteractionSessionSummary:
        with self._lock:
            session = self._open_session(session_id)
            del self._sessions[session_id]
        return InteractionSessionSummary(
            session_id,
            InteractionSessionStatus.CLOSED,
            session.created_at,
            datetime.now(timezone.utc),
            len(session.messages),
        )

    def clear(self) -> None:
        """Forget all active session content when the owning Core stops."""
        with self._lock:
            self._sessions.clear()

    def _open_session(self, session_id: str) -> _OpenSession:
        session = self._sessions.get(session_id)
        if session is None:
            raise InteractionSessionError("The interaction session is not open.")
        return session

    @staticmethod
    def _provider_text(history: tuple[tuple[str, str], ...], user_message: str) -> str:
        """Supply only bounded, attributed context; this is not a Core identity prompt."""
        history_text = "\n".join(f"{role}: {content}" for role, content in history)
        return (
            "You are a local text-generation provider assisting ALL-is-One. "
            "Do not claim to be ALL-is-One or to control its system. "
            "Your output is an AI-generated contribution and must not claim unprovided facts.\n\n"
            f"Previous temporary conversation:\n{history_text or '(none)'}\n\n"
            f"User: {user_message}\nAssistant:"
        )
