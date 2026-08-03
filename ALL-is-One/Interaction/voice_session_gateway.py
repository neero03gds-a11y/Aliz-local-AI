"""Token-transport-ready lifecycle gateway for bounded voice sessions."""

from __future__ import annotations

from threading import RLock

from Core.core import Core
from Core.voice_session import VoiceConversationSession, VoiceConversationSessionService, VoiceSessionState
from Interaction.action_review import MacOSActionReviewService
from Interaction.voice_capture import UnavailableVoiceCapture, VoiceCapturePort


class VoiceSessionGateway:
    """Own one local lifecycle record; never captures audio or stores transcripts."""

    def __init__(
        self,
        service: VoiceConversationSessionService | None = None,
        capture: VoiceCapturePort | None = None,
    ) -> None:
        self._service = service or VoiceConversationSessionService()
        self._capture = capture or UnavailableVoiceCapture()
        self._session: VoiceConversationSession | None = None
        self._lock = RLock()

    def status(self) -> dict[str, object]:
        with self._lock:
            if self._session is None:
                return self._view(None)
            self._session = self._service.refresh(self._session)
            return self._view(self._session)

    def prepare(self, core: Core, *, duration_seconds: int) -> dict[str, object]:
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return {"status": "rejected", "human_message": owner.human_message, "reason": owner.reason}
        with self._lock:
            if self._session is not None:
                self._session = self._service.refresh(self._session)
                if self._session.state not in {VoiceSessionState.STOPPED, VoiceSessionState.EXPIRED}:
                    return {"status": "rejected", "human_message": "Már létezik befejezetlen hangmunkamenet.", "reason": "voice_session_already_open"}
            self._session = self._service.create(duration_seconds=duration_seconds)
            return self._view(self._session, "A hangmunkamenet előkészítve. Mikrofonfigyelés még nem indult.")

    def transition(self, core: Core, *, session_id: str, target: str) -> dict[str, object]:
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return {"status": "rejected", "human_message": owner.human_message, "reason": owner.reason}
        try:
            target_state = VoiceSessionState(target)
        except ValueError as error:
            raise ValueError("Ismeretlen hangmunkamenet-állapot.") from error
        if target_state not in {VoiceSessionState.ACTIVE, VoiceSessionState.PAUSED, VoiceSessionState.STOPPED}:
            raise ValueError("Erre az állapotra nem kérhető közvetlen átmenet.")
        with self._lock:
            if self._session is None or self._session.session_id != session_id:
                return {"status": "failed", "human_message": "A hangmunkamenet nem található.", "reason": "voice_session_not_found"}
            self._session = self._service.refresh(self._session)
            previous = self._session.state
            try:
                candidate = self._service.transition(self._session, target_state)
            except ValueError as error:
                return {"status": "rejected", "human_message": "A kért hangmunkamenet-váltás nem engedélyezett.", "reason": str(error)}
            try:
                self._apply_capture_transition(candidate.session_id, previous, candidate.state)
            except RuntimeError as error:
                return {
                    "status": "rejected",
                    "human_message": "A natív hangfolyam jelenleg nem indítható.",
                    "reason": str(error),
                    "session": self._view(self._session)["session"],
                    "captures_audio": False,
                    "stores_transcript": False,
                }
            self._session = candidate
            message = {
                VoiceSessionState.ACTIVE: (
                    "A hangmunkamenet aktív; a natív macOS felismerő hallgat."
                    if self._capture.available
                    else "A hangmunkamenet aktív, de natív hangadapter nem érhető el."
                ),
                VoiceSessionState.PAUSED: "A hangmunkamenet szünetel; hang nem dolgozható fel.",
                VoiceSessionState.STOPPED: "A hangmunkamenet leállt és nem indítható újra.",
            }[self._session.state]
            return self._view(self._session, message)

    def drain_segments(self, core: Core, *, session_id: str) -> dict[str, object]:
        """Return volatile segments once, without adding them to Core state."""
        owner = MacOSActionReviewService._authentication(core)
        if owner.authentication is None:
            return {"status": "rejected", "human_message": owner.human_message, "reason": owner.reason}
        with self._lock:
            if self._session is None or self._session.session_id != session_id:
                return {"status": "failed", "human_message": "A hangmunkamenet nem található.", "reason": "voice_session_not_found"}
            self._session = self._service.refresh(self._session)
            if self._session.state is not VoiceSessionState.ACTIVE:
                return {"status": "rejected", "human_message": "Átirati szegmens csak aktív hangmunkamenetben olvasható.", "reason": "voice_session_not_active"}
            segments = self._capture.drain(session_id=session_id)
            return {
                "status": "success",
                "segments": [
                    {"sequence": item.sequence, "text": item.text, "created_at": item.created_at.isoformat(), "final": item.final}
                    for item in segments
                ],
                "persistent_transcript": False,
                "stores_transcript": False,
            }

    def close(self) -> None:
        """Fail closed during runtime shutdown, without requiring UI auth."""
        with self._lock:
            session = self._session
            if session is None or session.state in {VoiceSessionState.STOPPED, VoiceSessionState.EXPIRED}:
                return
            if self._capture.available:
                self._capture.stop(session_id=session.session_id)
            self._session = self._service.transition(session, VoiceSessionState.STOPPED)

    def _apply_capture_transition(
        self, session_id: str, previous: VoiceSessionState, target: VoiceSessionState
    ) -> None:
        if not self._capture.available:
            return
        if target is VoiceSessionState.ACTIVE:
            if previous is VoiceSessionState.PREPARED:
                self._capture.start(session_id=session_id, locale="hu_HU")
            else:
                self._capture.resume(session_id=session_id)
        elif target is VoiceSessionState.PAUSED:
            self._capture.pause(session_id=session_id)
        elif target is VoiceSessionState.STOPPED:
            self._capture.stop(session_id=session_id)

    def _view(self, session: VoiceConversationSession | None, message: str | None = None) -> dict[str, object]:
        if session is None:
            return {"status": "idle", "human_message": message or "Nincs előkészített hangmunkamenet.", "session": None, "captures_audio": False, "stores_transcript": False}
        return {
            "status": session.state.value,
            "human_message": message or f"Hangmunkamenet: {session.state.value}.",
            "session": {
                "session_id": session.session_id,
                "state": session.state.value,
                "created_at": session.created_at.isoformat(),
                "expires_at": session.expires_at.isoformat(),
                "updated_at": session.updated_at.isoformat(),
            },
            "captures_audio": bool(self._capture.available and session.state is VoiceSessionState.ACTIVE),
            "capture_available": self._capture.available,
            "stores_transcript": False,
        }
