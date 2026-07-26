"""Read-only facts about macOS voice facilities.

This module deliberately reports capability facts only. It does not start
microphone capture, request permissions, speak text or launch a background
listener. Those are future, separately approved Interaction/Integration
operations.
"""

from __future__ import annotations

import platform
import re
import subprocess
from collections.abc import Callable
from pathlib import Path
from typing import Any


class MacOSVoiceDiscovery:
    """Translate stable native voice facilities into platform facts."""

    _SAY_PATH = Path("/usr/bin/say")
    _SPEECH_FRAMEWORK_PATH = Path("/System/Library/Frameworks/Speech.framework")
    _PREFERRED_DEFAULT_VOICE = "Tünde (Premium)"

    def __init__(
        self,
        *,
        path_exists: Callable[[Path], bool] | None = None,
        runner: Callable[[tuple[str, ...]], str] | None = None,
    ) -> None:
        if platform.system() != "Darwin":
            raise RuntimeError("MacOSVoiceDiscovery can run only on macOS.")
        self._path_exists = path_exists or Path.exists
        self._runner = runner or self._run_voice_catalog

    def describe(self) -> dict[str, Any]:
        """Return facts without triggering OS permission prompts or audio."""
        speech_output_available = self._path_exists(self._SAY_PATH)
        native_recognition_framework_available = self._path_exists(self._SPEECH_FRAMEWORK_PATH)
        voices = self.list_voices() if speech_output_available else ()
        return {
            "speech_output": {
                "available": speech_output_available,
                "native_command": str(self._SAY_PATH) if speech_output_available else None,
                "voices": voices,
                "default_voice": self._default_voice(voices),
                "status": "discovered_only",
                "permission_requested": False,
            },
            "speech_input": {
                "available": False,
                "native_framework_available": native_recognition_framework_available,
                "status": "not_integrated",
                "microphone_capture_started": False,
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
            timeout=5,
        )
        return completed.stdout
