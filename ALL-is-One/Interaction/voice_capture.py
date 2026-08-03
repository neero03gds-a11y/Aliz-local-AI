"""Ephemeral capture boundary for a continuous voice session."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Protocol


@dataclass(frozen=True, slots=True)
class VoiceTranscriptSegment:
    """One volatile recognizer result; it must not become Core state."""

    sequence: int
    text: str
    created_at: datetime
    final: bool = True

    def __post_init__(self) -> None:
        if self.sequence < 1 or not self.text.strip():
            raise ValueError("Voice transcript segments require a sequence and text.")
        if self.created_at.tzinfo is None:
            raise ValueError("Voice transcript segment timestamps must be timezone-aware.")


class VoiceCapturePort(Protocol):
    """Platform-owned capture interface used only by an active Core session."""

    @property
    def available(self) -> bool: ...

    def start(self, *, session_id: str, locale: str) -> None: ...

    def pause(self, *, session_id: str) -> None: ...

    def resume(self, *, session_id: str) -> None: ...

    def stop(self, *, session_id: str) -> None: ...

    def drain(self, *, session_id: str) -> tuple[VoiceTranscriptSegment, ...]: ...


class UnavailableVoiceCapture:
    """Fail-closed default until a native platform bridge is installed."""

    available = False

    def start(self, *, session_id: str, locale: str) -> None:
        raise RuntimeError("voice_capture_unavailable")

    def pause(self, *, session_id: str) -> None:
        return None

    def resume(self, *, session_id: str) -> None:
        raise RuntimeError("voice_capture_unavailable")

    def stop(self, *, session_id: str) -> None:
        return None

    def drain(self, *, session_id: str) -> tuple[VoiceTranscriptSegment, ...]:
        return ()


def segment(sequence: int, text: str, *, final: bool = True) -> VoiceTranscriptSegment:
    """Small helper for platform adapters and their tests."""
    return VoiceTranscriptSegment(sequence, text.strip(), datetime.now(timezone.utc), final)
