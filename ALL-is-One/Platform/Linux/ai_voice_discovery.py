"""Prompt-free Linux local-AI, TTS, microphone and speech readiness facts."""

from __future__ import annotations

import os
import platform
import shutil
import socket
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path

from Platform.communication_capability import (
    CapabilityEvidence,
    LocalAICapabilitySnapshot,
    LocalAIRuntimeCapability,
    SpeechCapabilitySnapshot,
    SpeechVoiceCapability,
)
from Platform.local_neural_voice import LocalNeuralVoiceDiscovery


class LinuxAIVoiceCapabilityDiscovery:
    """Collect only bounded filesystem, executable and loopback readiness facts."""

    _RUNTIMES = (
        ("ollama", "ollama", "http://127.0.0.1:11434/api", 11434),
        ("llama_cpp", "llama-server", "http://127.0.0.1:8080", 8080),
    )
    _RECOGNIZERS = (
        ("vosk", "vosk-transcriber"),
        ("whisper", "whisper"),
        ("whisper_cpp", "whisper-cli"),
    )
    _MAX_VOICES = 200
    _MAX_VOICE_FILE_BYTES = 16_384

    def __init__(
        self,
        *,
        platform_name: str | None = None,
        which: Callable[[str], str | None] = shutil.which,
        endpoint_probe: Callable[[str, int], bool] | None = None,
        espeak_roots: tuple[Path, ...] | None = None,
        sound_root: Path = Path("/dev/snd"),
        proc_pcm: Path = Path("/proc/asound/pcm"),
        session_bus_present: bool | None = None,
        neural_voice_provider: Callable[[], tuple[dict[str, str], ...]] | None = None,
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        selected = platform_name or platform.system()
        if selected != "Linux":
            raise RuntimeError("Linux AI and voice discovery can run only on Linux.")
        self._which = which
        self._endpoint_probe = endpoint_probe or self._probe_loopback
        self._espeak_roots = espeak_roots if espeak_roots is not None else (
            Path("/usr/lib/x86_64-linux-gnu/espeak-ng-data/voices"),
            Path("/usr/share/espeak-ng-data/voices"),
            Path("/usr/share/espeak-data/voices"),
        )
        self._sound_root = sound_root
        self._proc_pcm = proc_pcm
        self._session_bus_present = session_bus_present
        self._neural_voice_provider = neural_voice_provider or self._local_neural_voices
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    def local_ai_snapshot(self) -> LocalAICapabilitySnapshot:
        runtimes = tuple(self._runtime_fact(*specification) for specification in self._RUNTIMES)
        return LocalAICapabilitySnapshot(
            "linux",
            runtimes,
            CapabilityEvidence("linux.executable_catalog+loopback_socket", self._clock()),
        )

    def speech_snapshot(self) -> SpeechCapabilitySnapshot:
        voices = self._voices()
        devices = self._microphone_devices()
        recognizers = tuple(
            {"recognizer_id": identifier, "command_path": path}
            for identifier, command in self._RECOGNIZERS
            if (path := self._trusted_command(command)) is not None
        )
        readable = any(device["readable"] is True for device in devices)
        permission = "granted" if readable else ("denied" if devices else "not_available")
        input_facts: dict[str, object] = {
            "available": bool(readable and recognizers),
            "status": "ready_for_explicit_integration" if readable and recognizers else "discovered_only",
            "permission": permission,
            "permission_prompt_supported": False,
            "permission_requested": False,
            "microphones": devices,
            "recognizers": recognizers,
            "capture_started": False,
            "audio_read": False,
            "execution_enabled": False,
        }
        secret_tool = self._trusted_command("secret-tool")
        session_bus = self._session_bus_present
        if session_bus is None:
            session_bus = bool(os.environ.get("DBUS_SESSION_BUS_ADDRESS"))
        credential_store = {
            "available": bool(secret_tool and session_bus),
            "mechanism": "secret_service" if secret_tool else None,
            "command_path": secret_tool,
            "session_agent_present": bool(session_bus),
            "status": "readiness_only",
            "credential_read": False,
            "credential_migrated": False,
            "execution_enabled": False,
        }
        return SpeechCapabilitySnapshot(
            "linux",
            voices,
            input_facts,
            credential_store,
            CapabilityEvidence("linux.filesystem+device_permissions", self._clock()),
        )

    def describe(self) -> dict[str, object]:
        return {
            "ai": self.local_ai_snapshot().to_dict(),
            "voice": self.speech_snapshot().to_dict(),
        }

    def _runtime_fact(self, identifier: str, command: str, endpoint: str, port: int) -> LocalAIRuntimeCapability:
        command_path = self._trusted_command(command)
        reachable = self._endpoint_probe("127.0.0.1", port)
        return LocalAIRuntimeCapability(
            identifier,
            bool(command_path or reachable),
            command_path,
            endpoint,
            reachable,
            "executable_catalog+fixed_loopback_endpoint",
        )

    def _voices(self) -> tuple[SpeechVoiceCapability, ...]:
        catalog: dict[str, SpeechVoiceCapability] = {}
        for root in self._espeak_roots:
            try:
                entries = sorted(path for path in root.rglob("*") if path.is_file() and not path.is_symlink())
            except OSError:
                continue
            for path in entries:
                voice = self._espeak_voice(root, path)
                if voice is not None:
                    catalog.setdefault(voice.voice_id, voice)
                if len(catalog) >= self._MAX_VOICES:
                    break
            if len(catalog) >= self._MAX_VOICES:
                break
        try:
            neural = self._neural_voice_provider()
        except OSError:
            neural = ()
        for item in neural:
            engine = item.get("engine_id")
            model = item.get("model_id")
            name = item.get("name")
            locale = item.get("locale")
            if all(isinstance(value, str) and value for value in (engine, model, name, locale)):
                voice = SpeechVoiceCapability(f"{engine}:{model}", name, locale, engine)
                catalog.setdefault(voice.voice_id, voice)
        return tuple(catalog[key] for key in sorted(catalog))[: self._MAX_VOICES]

    def _espeak_voice(self, root: Path, path: Path) -> SpeechVoiceCapability | None:
        try:
            if path.stat().st_size > self._MAX_VOICE_FILE_BYTES:
                return None
            lines = path.read_text(encoding="utf-8", errors="strict").splitlines()
            relative = path.relative_to(root).as_posix()
        except (OSError, UnicodeError, ValueError):
            return None
        fields: dict[str, str] = {}
        for line in lines:
            parts = line.strip().split(maxsplit=1)
            if len(parts) == 2 and parts[0] in {"language", "name"}:
                fields.setdefault(parts[0], parts[1].strip())
        locale = fields.get("language")
        if not locale:
            return None
        return SpeechVoiceCapability(
            f"espeak_ng:{relative}",
            fields.get("name") or path.name,
            locale.replace("-", "_"),
            "espeak_ng",
        )

    def _microphone_devices(self) -> tuple[dict[str, object], ...]:
        capture_ids: set[str] = set()
        try:
            if self._proc_pcm.stat().st_size <= 65_536:
                for line in self._proc_pcm.read_text(encoding="utf-8").splitlines():
                    prefix, _, capabilities = line.partition(":")
                    if "capture" in capabilities.casefold() and "-" in prefix:
                        card, device = (part.strip() for part in prefix.split("-", 1))
                        if card.isdigit() and device.isdigit():
                            capture_ids.add(f"hw:{int(card)},{int(device)}")
        except (OSError, UnicodeError):
            pass
        facts: list[dict[str, object]] = []
        for identifier in sorted(capture_ids):
            card, device = identifier.removeprefix("hw:").split(",", 1)
            candidates = tuple(sorted(self._sound_root.glob(f"pcmC{card}D{device}c")))
            readable = any(os.access(path, os.R_OK) for path in candidates)
            facts.append({"device_id": identifier, "readable": readable, "opened": False})
        return tuple(facts)

    def _trusted_command(self, command: str) -> str | None:
        candidate = self._which(command)
        if candidate is None:
            return None
        try:
            path = Path(candidate).resolve(strict=True)
        except OSError:
            return None
        return str(path) if path.is_file() and os.access(path, os.X_OK) else None

    @staticmethod
    def _probe_loopback(host: str, port: int) -> bool:
        if host != "127.0.0.1" or port not in {11434, 8080}:
            return False
        try:
            with socket.create_connection((host, port), timeout=0.05):
                return True
        except OSError:
            return False

    @staticmethod
    def _local_neural_voices() -> tuple[dict[str, str], ...]:
        return tuple(dict(item) for item in LocalNeuralVoiceDiscovery(platform_name="Linux").voices())
