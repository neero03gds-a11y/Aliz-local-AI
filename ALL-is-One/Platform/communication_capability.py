"""Platform-neutral, read-only local AI and speech capability snapshots."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType
from typing import Mapping
from urllib.parse import urlsplit


@dataclass(frozen=True, slots=True)
class CapabilityEvidence:
    source: str
    observed_at: datetime
    freshness_seconds: int = 0

    def __post_init__(self) -> None:
        if not self.source.strip() or self.observed_at.tzinfo is None or self.freshness_seconds < 0:
            raise ValueError("Capability evidence requires a source, timezone and non-negative freshness.")

    def to_dict(self) -> dict[str, object]:
        return {
            "source": self.source,
            "observed_at": self.observed_at.isoformat(),
            "freshness_seconds": self.freshness_seconds,
        }


@dataclass(frozen=True, slots=True)
class LocalAIRuntimeCapability:
    runtime_id: str
    available: bool
    command_path: str | None
    endpoint: str | None
    endpoint_reachable: bool
    evidence_source: str

    def __post_init__(self) -> None:
        if not self.runtime_id.strip() or not self.evidence_source.strip():
            raise ValueError("Local AI runtime facts require stable identifiers and provenance.")
        if self.endpoint is not None:
            parsed = urlsplit(self.endpoint)
            try:
                port = parsed.port
            except ValueError as error:
                raise ValueError("Local AI discovery requires a valid loopback endpoint.") from error
            if (
                parsed.scheme != "http"
                or parsed.hostname != "127.0.0.1"
                or port is None
                or parsed.username is not None
                or parsed.password is not None
                or parsed.query
                or parsed.fragment
            ):
                raise ValueError("Local AI discovery accepts loopback endpoints only.")
        if self.endpoint_reachable and self.endpoint is None:
            raise ValueError("A reachable runtime requires an explicit loopback endpoint.")

    def to_dict(self) -> dict[str, object]:
        reason = "endpoint_reachable" if self.endpoint_reachable else (
            "executable_available" if self.command_path is not None else "unavailable"
        )
        return {
            "runtime_id": self.runtime_id,
            "available": self.available,
            "command_available": self.command_path is not None,
            "command_path": self.command_path,
            "endpoint": self.endpoint,
            "endpoint_reachable": self.endpoint_reachable,
            "evidence_source": self.evidence_source,
            "reason": reason,
            "prompt_sent": False,
            "inference_started": False,
            "download_started": False,
            "execution_enabled": False,
        }


@dataclass(frozen=True, slots=True)
class LocalAICapabilitySnapshot:
    platform: str
    runtimes: tuple[LocalAIRuntimeCapability, ...]
    evidence: CapabilityEvidence

    def __post_init__(self) -> None:
        runtimes = tuple(self.runtimes)
        if not self.platform.strip() or len({item.runtime_id for item in runtimes}) != len(runtimes):
            raise ValueError("Local AI snapshots require a platform and unique runtime identifiers.")
        object.__setattr__(self, "runtimes", runtimes)

    def to_dict(self) -> dict[str, object]:
        runtime_facts = tuple(runtime.to_dict() for runtime in self.runtimes)
        by_id = {runtime.runtime_id: runtime.to_dict() for runtime in self.runtimes}
        return {
            **by_id,
            "platform": self.platform,
            "runtimes": runtime_facts,
            "available": any(runtime.available for runtime in self.runtimes),
            "status": "discovered_only",
            "prompt_sent": False,
            "inference_started": False,
            "download_started": False,
            "execution_enabled": False,
            "evidence": self.evidence.to_dict(),
        }


@dataclass(frozen=True, slots=True)
class SpeechVoiceCapability:
    voice_id: str
    name: str
    locale: str
    engine_id: str

    def __post_init__(self) -> None:
        if any(not value.strip() for value in (self.voice_id, self.name, self.locale, self.engine_id)):
            raise ValueError("Speech voice facts require stable non-empty fields.")

    def to_dict(self) -> dict[str, str]:
        return {
            "voice_id": self.voice_id,
            "name": self.name,
            "locale": self.locale,
            "engine_id": self.engine_id,
        }


@dataclass(frozen=True, slots=True)
class SpeechCapabilitySnapshot:
    platform: str
    voices: tuple[SpeechVoiceCapability, ...]
    input_facts: Mapping[str, object]
    credential_store_facts: Mapping[str, object]
    evidence: CapabilityEvidence

    def __post_init__(self) -> None:
        voices = tuple(self.voices)
        if not self.platform.strip() or len({item.voice_id for item in voices}) != len(voices):
            raise ValueError("Speech snapshots require a platform and unique voice identifiers.")
        object.__setattr__(self, "voices", voices)
        object.__setattr__(self, "input_facts", _freeze_mapping(self.input_facts))
        object.__setattr__(self, "credential_store_facts", _freeze_mapping(self.credential_store_facts))

    def to_dict(self) -> dict[str, object]:
        voice_facts = tuple(voice.to_dict() for voice in self.voices)
        speech_input = _thaw_mapping(self.input_facts)
        credential_store = _thaw_mapping(self.credential_store_facts)
        return {
            "platform": self.platform,
            "speech_output": {
                "available": bool(voice_facts),
                "voices": voice_facts,
                "status": "discovered_only",
                "execution_enabled": False,
                "audio_started": False,
                "content_read": False,
            },
            "speech_input": speech_input,
            "speech_input_permission": {
                "available": False,
                "status": speech_input.get("permission", "unknown"),
                "permission_requested": False,
                "execution_enabled": False,
            },
            "credential_store": credential_store,
            "interaction_routes": {
                "one_time_dictation": "voice_capture_port",
                "text_to_speech": "approved_speech_output_operation",
                "execution_enabled": False,
            },
            "continuous_listening": False,
            "audio_captured": False,
            "credential_read": False,
            "evidence": self.evidence.to_dict(),
        }


def _freeze_mapping(value: Mapping[str, object]) -> Mapping[str, object]:
    return MappingProxyType({key: _freeze_value(item) for key, item in value.items()})


def _freeze_value(value: object) -> object:
    if isinstance(value, Mapping):
        return _freeze_mapping(value)
    if isinstance(value, (list, tuple)):
        return tuple(_freeze_value(item) for item in value)
    return value


def _thaw_mapping(value: Mapping[str, object]) -> dict[str, object]:
    return {key: _thaw_value(item) for key, item in value.items()}


def _thaw_value(value: object) -> object:
    if isinstance(value, Mapping):
        return _thaw_mapping(value)
    if isinstance(value, tuple):
        return tuple(_thaw_value(item) for item in value)
    return value
