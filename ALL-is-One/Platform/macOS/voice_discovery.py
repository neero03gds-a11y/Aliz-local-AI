"""Read-only facts about macOS voice facilities.

This module deliberately reports capability facts only. It does not start
microphone capture, request permissions, speak text or launch a background
listener. Those are future, separately approved Interaction/Integration
operations.
"""

from __future__ import annotations

import platform
import re
import json
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path
from typing import Any

from Platform.local_neural_voice import LocalNeuralVoiceDiscovery


class MacOSVoiceDiscovery:
    """Translate stable native voice facilities into platform facts."""

    _SAY_PATH = Path("/usr/bin/say")
    _SPEECH_FRAMEWORK_PATH = Path("/System/Library/Frameworks/Speech.framework")
    _AVFOUNDATION_FRAMEWORK_PATH = Path("/System/Library/Frameworks/AVFoundation.framework")
    _PREFERRED_DEFAULT_VOICE = "Tünde (Premium)"

    def __init__(
        self,
        *,
        path_exists: Callable[[Path], bool] | None = None,
        runner: Callable[[tuple[str, ...]], str] | None = None,
        speech_input_runner: Callable[[tuple[str, ...]], str] | None = None,
        swift_binary: str | None = None,
        platform_name: str | None = None,
        local_neural_voice_provider: Callable[[], tuple[dict[str, str], ...]] | None = None,
    ) -> None:
        if (platform_name or platform.system()) != "Darwin":
            raise RuntimeError("MacOSVoiceDiscovery can run only on macOS.")
        self._path_exists = path_exists or Path.exists
        self._runner = runner or self._run_voice_catalog
        self._swift_binary = swift_binary if swift_binary is not None else shutil.which("swift")
        self._speech_input_runner = speech_input_runner or self._run_speech_input_facts
        self._local_neural_voice_provider = (
            local_neural_voice_provider
            or (lambda: tuple(dict(item) for item in LocalNeuralVoiceDiscovery().voices()))
        )

    def describe(self) -> dict[str, Any]:
        """Return facts without triggering OS permission prompts or audio."""
        speech_output_available = self._path_exists(self._SAY_PATH)
        native_recognition_framework_available = self._path_exists(self._SPEECH_FRAMEWORK_PATH)
        native_microphone_framework_available = self._path_exists(self._AVFOUNDATION_FRAMEWORK_PATH)
        voices = self.list_output_voices() if speech_output_available else ()
        speech_input = self._speech_input_facts(
            native_recognition_framework_available, native_microphone_framework_available
        )
        return {
            "speech_output": {
                "available": speech_output_available,
                "native_command": str(self._SAY_PATH) if speech_output_available else None,
                "voices": voices,
                "default_voice": self._default_voice(voices),
                "status": "discovered_only",
                "permission_requested": False,
            },
            "speech_input": speech_input,
            "speech_input_permission": {
                "available": speech_input["status"] == "permission_not_determined",
                "status": speech_input["status"],
                "supported_locales": speech_input["supported_locales"],
                "permission_requested": False,
            },
            "continuous_listening": False,
        }

    def list_voices(self, *, maximum_results: int = 100) -> tuple[dict[str, str], ...]:
        """Read the native voice catalogue without producing speech."""
        if maximum_results < 1:
            raise ValueError("Voice listing requires a positive result limit.")
        try:
            output = self._runner((str(self._SAY_PATH), "-v", "?"))
        except (OSError, subprocess.SubprocessError):
            return ()
        voices = [voice for line in output.splitlines() if (voice := self._parse_voice(line))]
        return tuple(voices[:maximum_results])

    def list_output_voices(self, *, maximum_results: int = 100) -> tuple[dict[str, str], ...]:
        """Merge native voices with complete optional local neural engines."""
        if maximum_results < 1:
            raise ValueError("Voice listing requires a positive result limit.")
        native = self.list_voices(maximum_results=maximum_results)
        try:
            neural = self._local_neural_voice_provider()
        except OSError:
            neural = ()
        combined = (*native, *(dict(item) for item in neural if isinstance(item, dict)))
        return tuple(combined[:maximum_results])

    def _speech_input_facts(
        self, recognition_framework_available: bool, microphone_framework_available: bool
    ) -> dict[str, Any]:
        """Read status and locales without requesting access or opening audio input."""
        base: dict[str, Any] = {
            "available": False,
            "native_framework_available": recognition_framework_available,
            "native_microphone_framework_available": microphone_framework_available,
            "microphone_authorization": "unknown",
            "speech_recognition_authorization": "unknown",
            "supported_locales": (),
            "preferred_locale": "hu_HU",
            "preferred_locale_available": False,
            "microphone_capture_started": False,
            "permission_requested": False,
        }
        if not recognition_framework_available or not microphone_framework_available:
            return {**base, "status": "native_framework_unavailable"}
        if self._swift_binary is None:
            return {**base, "status": "native_status_probe_unavailable"}
        try:
            raw = self._speech_input_runner((self._swift_binary, str(self._speech_input_helper_path())))
            facts = json.loads(raw)
        except (OSError, ValueError, json.JSONDecodeError, subprocess.SubprocessError):
            return {**base, "status": "native_status_probe_unavailable"}
        microphone = facts.get("microphone_authorization")
        recognition = facts.get("speech_recognition_authorization")
        locales = facts.get("supported_locales")
        if not isinstance(microphone, str) or not isinstance(recognition, str) or not isinstance(locales, list):
            return {**base, "status": "native_status_probe_unavailable"}
        clean_locales = tuple(item for item in locales[:100] if isinstance(item, str) and item)
        ready = microphone == "authorized" and recognition == "authorized"
        if ready:
            status = "ready_for_explicit_integration"
        elif "not_determined" in {microphone, recognition}:
            status = "permission_not_determined"
        elif "denied" in {microphone, recognition}:
            status = "permission_denied"
        else:
            status = "not_available"
        return {
            **base,
            "available": ready,
            "microphone_authorization": microphone,
            "speech_recognition_authorization": recognition,
            "supported_locales": clean_locales,
            "preferred_locale_available": "hu_HU" in clean_locales,
            "status": status,
        }

    @classmethod
    def _default_voice(cls, voices: tuple[dict[str, str], ...]) -> dict[str, str | None]:
        """Prefer the agreed local Hungarian voice without assuming it exists everywhere."""
        if any(voice["name"] == cls._PREFERRED_DEFAULT_VOICE for voice in voices):
            return {
                "selection": "preferred_local_voice",
                "name": cls._PREFERRED_DEFAULT_VOICE,
                "source": "all_is_one_default",
            }
        return {"selection": "system_default", "name": None, "source": "macos"}

    @staticmethod
    def _parse_voice(line: str) -> dict[str, str] | None:
        match = re.match(r"^(?P<name>.+?)\s{2,}(?P<locale>[a-z]{2}_[A-Z]{2})\s+#\s?(?P<sample>.*)$", line)
        if match is None:
            return None
        return {
            "name": match.group("name").strip(),
            "locale": match.group("locale"),
            "sample": match.group("sample"),
        }

    @staticmethod
    def _run_voice_catalog(command: tuple[str, ...]) -> str:
        completed = subprocess.run(
            command,
            check=True,
            shell=False,
            capture_output=True,
            text=True,
            # The first macOS voice catalogue query can take several seconds
            # while the system loads installed and downloadable voices.
            timeout=15,
        )
        return completed.stdout

    @staticmethod
    def _speech_input_helper_path() -> Path:
        return Path(__file__).with_name("speech_input_discovery.swift")

    @staticmethod
    def _run_speech_input_facts(command: tuple[str, ...]) -> str:
        completed = subprocess.run(
            command,
            check=True,
            shell=False,
            capture_output=True,
            text=True,
            timeout=20,
        )
        return completed.stdout
