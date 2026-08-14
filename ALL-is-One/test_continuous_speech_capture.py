from __future__ import annotations

import time
from threading import Event

from Integrations.macOS.continuous_speech_capture import MacOSContinuousSpeechCapture
from Integrations.macOS.speech_transcription_integration import SpeechTranscriptionResult


def test_capture_produces_volatile_segments_and_obeys_pause_stop() -> None:
    calls: list[str] = []

    def transcribe(locale: str, cancel: Event) -> SpeechTranscriptionResult:
        calls.append(locale)
        if len(calls) == 1:
            return SpeechTranscriptionResult(transcript="Első mondat.")
        cancel.wait(timeout=0.2)
        return SpeechTranscriptionResult(reason="speech_transcription_cancelled")

    capture = MacOSContinuousSpeechCapture(transcribe=transcribe, platform_name="Darwin")
    capture.start(session_id="voice-1", locale="hu_HU")
    deadline = time.monotonic() + 1
    segments = ()
    while not segments and time.monotonic() < deadline:
        segments = capture.drain(session_id="voice-1")
        time.sleep(0.01)
    assert [item.text for item in segments] == ["Első mondat."]
    assert capture.drain(session_id="voice-1") == ()

    capture.pause(session_id="voice-1")
    assert capture.drain(session_id="voice-1") == ()
    capture.resume(session_id="voice-1")
    capture.stop(session_id="voice-1")
    assert capture.drain(session_id="voice-1") == ()


def test_capture_rejects_another_session() -> None:
    capture = MacOSContinuousSpeechCapture(
        transcribe=lambda _locale, _cancel: SpeechTranscriptionResult(reason="none"),
        platform_name="Darwin",
    )
    capture.start(session_id="voice-1", locale="hu_HU")
    try:
        capture.pause(session_id="voice-2")
    except RuntimeError as error:
        assert str(error) == "voice_capture_session_mismatch"
    else:
        raise AssertionError("A different session must not control capture.")
    capture.stop(session_id="voice-1")


def test_injected_transcriber_does_not_bypass_platform_guard() -> None:
    capture = MacOSContinuousSpeechCapture(
        transcribe=lambda _locale, _cancel: SpeechTranscriptionResult(reason="none"),
        platform_name="Linux",
    )

    assert capture.available is False
