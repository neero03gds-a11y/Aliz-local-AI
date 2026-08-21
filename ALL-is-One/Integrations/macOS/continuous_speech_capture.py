"""Bounded macOS capture loop for one active Core voice session."""

from __future__ import annotations

import platform
import shutil
from collections import deque
from collections.abc import Callable
from threading import Event, RLock, Thread

from Integrations.macOS.speech_transcription_integration import (
    MacOSSpeechTranscriptionIntegration,
    SpeechTranscriptionResult,
)
from Interaction.voice_capture import VoiceTranscriptSegment, segment


class MacOSContinuousSpeechCapture:
    """Produce volatile utterance segments while the Core session is active.

    No audio file is created. Transcripts live only in this bounded in-memory
    queue and leave it permanently when the Dashboard drains them.
    """

    MAX_PENDING_SEGMENTS = 8

    def __init__(
        self,
        *,
        transcribe: Callable[[str, Event], SpeechTranscriptionResult] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._transcribe_injected = transcribe is not None
        integration = MacOSSpeechTranscriptionIntegration()
        self._transcribe = transcribe or (
            lambda locale, cancel: integration.transcribe_once(
                locale=locale, cancel_event=cancel
            )
        )
        self._platform_name = platform_name or platform.system()
        self._lock = RLock()
        self._wake = Event()
        self._cancel_attempt = Event()
        self._stopped = Event()
        self._active = False
        self._session_id: str | None = None
        self._locale = "hu_HU"
        self._sequence = 0
        self._pending: deque[VoiceTranscriptSegment] = deque(maxlen=self.MAX_PENDING_SEGMENTS)
        self._thread: Thread | None = None

    @property
    def available(self) -> bool:
        return self._platform_name == "Darwin" and (
            self._transcribe_injected or shutil.which("swiftc") is not None
        )

    def start(self, *, session_id: str, locale: str) -> None:
        if not self.available:
            raise RuntimeError("voice_capture_unavailable")
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                raise RuntimeError("voice_capture_already_running")
            self._session_id = session_id
            self._locale = locale
            self._active = True
            self._stopped.clear()
            self._cancel_attempt.clear()
            self._wake.set()
            self._thread = Thread(target=self._run, name="all-is-one-voice-capture", daemon=True)
            self._thread.start()

    def pause(self, *, session_id: str) -> None:
        self._require_session(session_id)
        with self._lock:
            self._active = False
            self._cancel_attempt.set()
            self._wake.clear()

    def resume(self, *, session_id: str) -> None:
        self._require_session(session_id)
        with self._lock:
            if self._stopped.is_set():
                raise RuntimeError("voice_capture_stopped")
            self._cancel_attempt.clear()
            self._active = True
            self._wake.set()

    def stop(self, *, session_id: str) -> None:
        self._require_session(session_id)
        with self._lock:
            self._active = False
            self._stopped.set()
            self._cancel_attempt.set()
            self._wake.set()
            thread = self._thread
        if thread is not None:
            thread.join(timeout=3)

    def drain(self, *, session_id: str) -> tuple[VoiceTranscriptSegment, ...]:
        self._require_session(session_id)
        with self._lock:
            result = tuple(self._pending)
            self._pending.clear()
            return result

    def _run(self) -> None:
        while not self._stopped.is_set():
            self._wake.wait(timeout=0.25)
            with self._lock:
                active = self._active
                locale = self._locale
            if not active or self._stopped.is_set():
                continue
            self._cancel_attempt.clear()
            result = self._transcribe(locale, self._cancel_attempt)
            if result.transcript and not self._cancel_attempt.is_set():
                with self._lock:
                    if self._active and not self._stopped.is_set():
                        self._sequence += 1
                        self._pending.append(segment(self._sequence, result.transcript))

    def _require_session(self, session_id: str) -> None:
        with self._lock:
            if self._session_id != session_id:
                raise RuntimeError("voice_capture_session_mismatch")
