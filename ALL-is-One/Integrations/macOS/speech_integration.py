"""Bounded macOS voice-preview execution after Core approval.

This Integration can speak a macOS voice sample or one bounded fragment that
the local Web UI user explicitly selected and the Core approved. It cannot
read files, the clipboard or arbitrary application content.
"""

from __future__ import annotations

import platform
import subprocess
from threading import Lock
from collections.abc import Callable
from typing import Mapping

from Core.action_authorization import ApprovedAction
from Core.action_execution import ActionExecutionResult, ActionExecutionStatus
from Platform.macOS.voice_discovery import MacOSVoiceDiscovery


class MacOSSpeechPreviewIntegration:
    """Speak one revalidated, operating-system supplied voice sample."""

    VOICE_PREVIEW = "macos.speech.preview_voice"
    TEXT_READBACK = "macos.speech.read_text"
    MAX_READBACK_CHARACTERS = 12_000

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], None] | None = None,
        catalog_provider: Callable[[], tuple[Mapping[str, str], ...]] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._runner = runner
        self._catalog_provider = catalog_provider or self._list_voices
        self._platform_name = platform_name or platform.system()
        self._process: subprocess.Popen[bytes] | None = None
        self._process_lock = Lock()

    def execute(self, approved_action: ApprovedAction) -> ActionExecutionResult:
        if self._platform_name != "Darwin":
            return self._result(
                approved_action, ActionExecutionStatus.NOT_EXECUTABLE,
                "macOS speech preview is available only on macOS.",
            )
        try:
            command = self._command_for(approved_action)
        except (ValueError, OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.NOT_EXECUTABLE, str(error))
        try:
            if self._runner is not None:
                self._runner(command)
            else:
                self._launch_speech(command)
        except (OSError, subprocess.SubprocessError) as error:
            return self._result(approved_action, ActionExecutionStatus.FAILED, str(error))
        return self._result(approved_action, ActionExecutionStatus.SUCCESS)

    def stop(self) -> bool:
        """Stop only the readback process launched by this Integration."""
        with self._process_lock:
            process = self._process
            self._process = None
        if process is None or process.poll() is not None:
            return False
        process.terminate()
        return True

    def _command_for(self, approved_action: ApprovedAction) -> tuple[str, ...]:
        if approved_action.action not in {self.VOICE_PREVIEW, self.TEXT_READBACK}:
            raise ValueError("The approved action is not a supported macOS speech preview.")
        if approved_action.capability != "speech_output":
            raise ValueError("The approved action capability does not match macOS speech preview.")
        voice_name = approved_action.parameters.get("voice_name")
        if not voice_name:
            raise ValueError("The approved action is missing 'voice_name'.")
        voice = next((item for item in self._catalog_provider() if item.get("name") == voice_name), None)
        if voice is None:
            raise ValueError("The approved macOS voice is no longer present in the local catalog.")
        if approved_action.action == self.VOICE_PREVIEW:
            text = voice.get("sample")
            if not text:
                raise ValueError("The selected macOS voice has no local preview sample.")
        else:
            text = approved_action.parameters.get("text")
            if not text:
                raise ValueError("The approved text readback is missing text.")
            if len(text) > self.MAX_READBACK_CHARACTERS:
                raise ValueError("The approved text readback exceeds the local safety limit.")
            rate = self._bounded_integer(approved_action.parameters, "rate", 80, 260)
            pitch = self._bounded_integer(approved_action.parameters, "pitch", 0, 100)
            volume = self._bounded_integer(approved_action.parameters, "volume", 0, 100)
            # macOS speech commands keep pitch and volume inside the local
            # synthesizer; the exact approved text remains separately audited.
            text = f"[[pbas {pitch}]][[volm {volume / 100:.2f}]]{text}"
            return ("/usr/bin/say", "-v", voice_name, "-r", str(rate), "--", text)
        return ("/usr/bin/say", "-v", voice_name, "--", text)

    @staticmethod
    def _bounded_integer(parameters: Mapping[str, object], name: str, minimum: int, maximum: int) -> int:
        value = parameters.get(name)
        try:
            parsed = int(value) if isinstance(value, str) else -1
        except ValueError:
            parsed = -1
        if not minimum <= parsed <= maximum:
            raise ValueError(f"The approved speech parameter '{name}' is outside its allowed range.")
        return parsed

    @staticmethod
    def _list_voices() -> tuple[Mapping[str, str], ...]:
        return MacOSVoiceDiscovery().list_voices()

    def _launch_speech(self, command: tuple[str, ...]) -> None:
        self.stop()
        process = subprocess.Popen(command, shell=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with self._process_lock:
            self._process = process

    @staticmethod
    def _result(
        approved_action: ApprovedAction,
        status: ActionExecutionStatus,
        reason: str | None = None,
    ) -> ActionExecutionResult:
        return ActionExecutionResult(
            approved_action.id, approved_action.action, approved_action.capability,
            approved_action.parameters, status, reason,
        )
