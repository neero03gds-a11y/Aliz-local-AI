"""One bounded, visible macOS speech-to-text attempt."""

from __future__ import annotations

import json
import plistlib
import shutil
import subprocess
import tempfile
import platform
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from threading import Event

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus


@dataclass(frozen=True, slots=True)
class SpeechTranscriptionResult:
    transcript: str | None = None
    reason: str | None = None


class MacOSSpeechTranscriptionIntegration:
    """One short local transcription after a consumed Core authorisation.

    Audio is streamed only to the native recognizer.  The transcript is a
    short-lived return value for the caller; neither it nor a native error is
    written into the Core action audit.
    """

    ACTION = "macos.speech.transcribe_once"
    CAPABILITY = "speech_input"

    def __init__(
        self,
        *,
        attempt: Callable[[str], SpeechTranscriptionResult] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._attempt = attempt or (lambda locale: self.transcribe_once(locale=locale))
        self._platform_name = platform_name or platform.system()

    def execute(
        self, approved_action: ApprovedAction
    ) -> tuple[ActionExecutionResult, SpeechTranscriptionResult]:
        """Make exactly one native attempt and return a non-persistent result."""
        if self._platform_name != "Darwin":
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "macos_required"), SpeechTranscriptionResult(reason="macos_required")
        if approved_action.action != self.ACTION or approved_action.capability != self.CAPABILITY:
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_approved_action"), SpeechTranscriptionResult(reason="unsupported_approved_action")
        locale = approved_action.parameters.get("locale")
        if locale != "hu_HU":
            return self._execution(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, "unsupported_locale"), SpeechTranscriptionResult(reason="unsupported_locale")
        outcome = self._attempt(locale)
        if outcome.transcript is not None and outcome.transcript.strip():
            return self._execution(approved_action, ActionExecutionStatus.SUCCESS), SpeechTranscriptionResult(transcript=outcome.transcript.strip())
        # Native exception text can contain user or system data.  Expose a
        # stable public result instead, and keep the audit content-free.
        return self._execution(approved_action, ActionExecutionStatus.FAILED, "speech_transcription_failed"), SpeechTranscriptionResult(reason=outcome.reason or "speech_transcription_failed")

    def transcribe_once(
        self, *, locale: str = "hu_HU", cancel_event: Event | None = None
    ) -> SpeechTranscriptionResult:
        if locale != "hu_HU":
            return SpeechTranscriptionResult(reason="unsupported_locale")
        swiftc = shutil.which("swiftc")
        if swiftc is None:
            return SpeechTranscriptionResult(reason="swift_compiler_unavailable")
        with tempfile.TemporaryDirectory(prefix="all-is-one-speech-") as directory:
            root = Path(directory)
            app = root / "ALL-is-One Speech Input.app"
            contents = app / "Contents"
            executable = contents / "MacOS" / "ALL-is-One-Speech-Input"
            output = root / "transcript.json"
            executable.parent.mkdir(parents=True)
            with (contents / "Info.plist").open("wb") as stream:
                plistlib.dump({
                    "CFBundleExecutable": executable.name,
                    "CFBundleIdentifier": "local.all-is-one.speech-input",
                    "CFBundleName": "ALL-is-One Speech Input",
                    "CFBundlePackageType": "APPL",
                    "CFBundleVersion": "1",
                    "NSMicrophoneUsageDescription": "Az ALL-is-One egy jóváhagyott hangüzenethez használja a mikrofont.",
                    "NSSpeechRecognitionUsageDescription": "Az ALL-is-One a jóváhagyott hangüzenetet szöveggé alakítja.",
                }, stream)
            try:
                subprocess.run((swiftc, str(self._helper_path()), "-o", str(executable)), check=True, timeout=60)
                subprocess.run(("/usr/bin/codesign", "--force", "--sign", "-", str(app)), check=True, timeout=30)
                process = subprocess.Popen((str(executable), str(output)), shell=False)
                deadline = time.monotonic() + 20
                while process.poll() is None:
                    if cancel_event is not None and cancel_event.is_set():
                        process.terminate()
                        try:
                            process.wait(timeout=2)
                        except subprocess.TimeoutExpired:
                            process.kill()
                        return SpeechTranscriptionResult(reason="speech_transcription_cancelled")
                    if time.monotonic() >= deadline:
                        process.terminate()
                        return SpeechTranscriptionResult(reason="speech_timeout")
                    time.sleep(0.05)
                if process.returncode != 0:
                    return SpeechTranscriptionResult(reason="native_transcription_unavailable")
                data = json.loads(output.read_text(encoding="utf-8"))
            except (OSError, ValueError, subprocess.SubprocessError):
                return SpeechTranscriptionResult(reason="native_transcription_unavailable")
        transcript = data.get("transcript")
        if data.get("status") == "success" and isinstance(transcript, str) and transcript.strip():
            return SpeechTranscriptionResult(transcript=transcript.strip())
        return SpeechTranscriptionResult(reason=str(data.get("reason") or "speech_transcription_failed"))

    @staticmethod
    def _helper_path() -> Path:
        return Path(__file__).with_name("speech_transcription.swift")

    @staticmethod
    def _execution(
        action: ApprovedAction, status: ActionExecutionStatus, reason: str | None = None
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            action.id, action.action, action.capability, action.parameters, status, reason
        )
