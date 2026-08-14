from __future__ import annotations

from datetime import datetime, timezone
import json
import platform
from pathlib import Path
from tempfile import TemporaryDirectory
from types import MappingProxyType

import pytest

from Core.capability_registry import CapabilityRegistry
from Platform.communication_capability import (
    CapabilityEvidence,
    LocalAICapabilitySnapshot,
    LocalAIRuntimeCapability,
    SpeechCapabilitySnapshot,
    SpeechVoiceCapability,
)
from Platform.Linux.ai_voice_discovery import LinuxAIVoiceCapabilityDiscovery
from Platform.Linux.discovery import LinuxDiscovery


NOW = datetime(2026, 8, 14, 9, 0, tzinfo=timezone.utc)


def test_platform_neutral_local_ai_snapshot_is_loopback_only_and_non_executing() -> None:
    runtime = LocalAIRuntimeCapability(
        "ollama", True, "/usr/bin/ollama", "http://127.0.0.1:11434/api", True, "test"
    )
    snapshot = LocalAICapabilitySnapshot("linux", (runtime,), CapabilityEvidence("test", NOW)).to_dict()

    assert snapshot["ollama"]["available"] is True
    assert snapshot["ollama"]["prompt_sent"] is False
    assert snapshot["ollama"]["inference_started"] is False
    assert snapshot["ollama"]["download_started"] is False
    assert snapshot["execution_enabled"] is False
    with pytest.raises(ValueError, match="loopback"):
        LocalAIRuntimeCapability("remote", True, None, "https://example.com", True, "test")
    with pytest.raises(ValueError, match="loopback"):
        LocalAIRuntimeCapability(
            "deceptive", True, None, "http://127.0.0.1:11434@remote.example", True, "test"
        )


def test_linux_local_ai_discovery_uses_only_fixed_executables_and_loopback_endpoints() -> None:
    probes: list[tuple[str, int]] = []
    with TemporaryDirectory() as directory:
        root = Path(directory); ollama = root / "ollama"; ollama.touch(mode=0o700)
        discovery = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux",
            which=lambda command: str(ollama) if command == "ollama" else None,
            endpoint_probe=lambda host, port: probes.append((host, port)) or port == 11434,
            espeak_roots=(),
            sound_root=root / "snd",
            proc_pcm=root / "pcm",
            neural_voice_provider=lambda: (),
            clock=lambda: NOW,
        )
        result = discovery.local_ai_snapshot().to_dict()

    assert probes == [("127.0.0.1", 11434), ("127.0.0.1", 8080)]
    assert result["ollama"]["command_path"] == str(ollama.resolve())
    assert result["ollama"]["endpoint_reachable"] is True
    assert result["ollama"]["reason"] == "endpoint_reachable"
    assert result["llama_cpp"]["available"] is False
    assert result["prompt_sent"] is False and result["inference_started"] is False


def test_linux_tts_catalog_is_content_free_bounded_and_has_stable_voice_ids() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); voices = root / "voices"; voices.mkdir()
        (voices / "hu").write_text("language hu-HU\nname Hungarian Test\n", encoding="utf-8")
        discovery = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux", which=lambda _command: None,
            endpoint_probe=lambda _host, _port: False, espeak_roots=(voices,),
            sound_root=root / "snd", proc_pcm=root / "pcm",
            neural_voice_provider=lambda: ({
                "name": "Local Neural", "locale": "hu_HU", "engine_id": "sherpa_onnx",
                "model_id": "model-one", "sample": "must not escape",
            },), clock=lambda: NOW,
        )
        result = discovery.speech_snapshot().to_dict()

    catalog = result["speech_output"]["voices"]
    assert catalog == (
        {"voice_id": "espeak_ng:hu", "name": "Hungarian Test", "locale": "hu_HU", "engine_id": "espeak_ng"},
        {"voice_id": "sherpa_onnx:model-one", "name": "Local Neural", "locale": "hu_HU", "engine_id": "sherpa_onnx"},
    )
    assert "sample" not in json.dumps(catalog)
    assert result["speech_output"]["audio_started"] is False


def test_linux_tts_catalog_rejects_symlinked_voice_metadata() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); voices = root / "voices"; voices.mkdir()
        external = root / "external-voice"; external.write_text("language hu-HU\nname External\n", encoding="utf-8")
        (voices / "linked").symlink_to(external)
        discovery = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux", which=lambda _command: None,
            endpoint_probe=lambda _host, _port: False, espeak_roots=(voices,),
            sound_root=root / "snd", proc_pcm=root / "pcm",
            neural_voice_provider=lambda: (), clock=lambda: NOW,
        )

        assert discovery.speech_snapshot().to_dict()["speech_output"]["voices"] == ()


def test_linux_tts_catalog_rejects_oversized_metadata_and_bounds_tree_scan() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); voices = root / "voices"; voices.mkdir()
        (voices / "oversized").write_bytes(b"language hu-HU\n" + b"x" * 20_000)
        for index in range(LinuxAIVoiceCapabilityDiscovery._MAX_VOICE_SCAN_ENTRIES + 25):
            (voices / f"voice-{index:04d}").write_text(
                f"language hu-HU\nname Voice {index}\n", encoding="utf-8"
            )
        discovery = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux", which=lambda _command: None,
            endpoint_probe=lambda _host, _port: False, espeak_roots=(voices,),
            sound_root=root / "snd", proc_pcm=root / "pcm",
            neural_voice_provider=lambda: (), clock=lambda: NOW,
        )
        result = discovery.speech_snapshot().to_dict()

    catalog = result["speech_output"]["voices"]
    assert len(catalog) <= LinuxAIVoiceCapabilityDiscovery._MAX_VOICES
    assert all(item["voice_id"] != "espeak_ng:oversized" for item in catalog)


def test_linux_microphone_and_recognizer_readiness_never_opens_audio_or_prompts() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory); sound = root / "snd"; sound.mkdir(); microphone = sound / "pcmC1D2c"; microphone.touch(mode=0o600)
        pcm = root / "pcm"; pcm.write_text("01-02: Test capture : capture 1\n", encoding="utf-8")
        recognizer = root / "whisper"; recognizer.touch(mode=0o700)
        secret_tool = root / "secret-tool"; secret_tool.touch(mode=0o700)
        discovery = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux",
            which=lambda command: str(recognizer) if command == "whisper" else (str(secret_tool) if command == "secret-tool" else None),
            endpoint_probe=lambda _host, _port: False,
            espeak_roots=(), sound_root=sound, proc_pcm=pcm,
            session_bus_present=True, neural_voice_provider=lambda: (), clock=lambda: NOW,
        )
        result = discovery.speech_snapshot().to_dict()

    speech_input = result["speech_input"]
    assert speech_input["available"] is True
    assert speech_input["permission"] == "granted"
    assert speech_input["permission_requested"] is False
    assert speech_input["microphones"] == ({"device_id": "hw:1,2", "readable": True, "opened": False},)
    assert speech_input["recognizers"] == ({"recognizer_id": "whisper", "command_path": str(recognizer.resolve())},)
    assert speech_input["capture_started"] is False and speech_input["audio_read"] is False
    assert result["credential_store"]["available"] is True
    assert result["credential_store"]["credential_read"] is False


def test_missing_linux_audio_components_are_truthfully_unavailable() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        discovery = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux", which=lambda _command: None,
            endpoint_probe=lambda _host, _port: False, espeak_roots=(),
            sound_root=root / "missing-snd", proc_pcm=root / "missing-pcm",
            session_bus_present=False, neural_voice_provider=lambda: (), clock=lambda: NOW,
        )
        result = discovery.speech_snapshot().to_dict()

    assert result["speech_output"]["available"] is False
    assert result["speech_input"]["available"] is False
    assert result["speech_input"]["permission"] == "not_available"
    assert result["credential_store"]["available"] is False
    assert result["continuous_listening"] is False and result["audio_captured"] is False


def test_speech_snapshot_routes_future_operations_to_shared_interaction_contracts() -> None:
    input_facts = {"available": False, "permission": "not_available", "devices": [{"opened": False}]}
    snapshot = SpeechCapabilitySnapshot(
        "linux",
        (SpeechVoiceCapability("engine:voice", "Voice", "en_US", "engine"),),
        input_facts,
        {"available": False, "credential_read": False},
        CapabilityEvidence("test", NOW),
    )
    input_facts["devices"][0]["opened"] = True
    assert isinstance(snapshot.input_facts, MappingProxyType)
    assert snapshot.input_facts["devices"][0]["opened"] is False
    with pytest.raises(TypeError):
        snapshot.input_facts["available"] = True
    result = snapshot.to_dict()

    assert result["interaction_routes"] == {
        "one_time_dictation": "voice_capture_port",
        "text_to_speech": "approved_speech_output_operation",
        "execution_enabled": False,
    }
    registry = CapabilityRegistry.from_discovery({"platform": {"system": "Linux"}, "voice": result})
    assert registry.is_available("speech_output") is True
    assert registry.is_available("speech_input") is False


def test_capability_registry_accepts_verified_ollama_endpoint_without_cli() -> None:
    registry = CapabilityRegistry.from_discovery({
        "platform": {"system": "Linux"},
        "ai": {"ollama": {"available": True, "command_available": False, "endpoint_reachable": True}},
    })

    assert registry.is_available("ollama") is True


def test_linux_discovery_normalizes_ai_and_speech_without_execution() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        communication = LinuxAIVoiceCapabilityDiscovery(
            platform_name="Linux", which=lambda _command: None,
            endpoint_probe=lambda _host, _port: False, espeak_roots=(),
            sound_root=root / "snd", proc_pcm=root / "pcm",
            session_bus_present=False, neural_voice_provider=lambda: (), clock=lambda: NOW,
        )
        discovery = LinuxDiscovery(communication_discovery=communication)
        snapshot = discovery.run()

    assert snapshot["ai"] == discovery.discover_local_ai_capability()
    assert snapshot["voice"] == discovery.discover_speech_capability()
    assert snapshot["voice"]["interaction_routes"]["execution_enabled"] is False
    json.dumps(snapshot)


def test_non_linux_ai_voice_discovery_is_platform_guarded() -> None:
    with pytest.raises(RuntimeError, match="only on Linux"):
        LinuxAIVoiceCapabilityDiscovery(platform_name="Darwin")


@pytest.mark.skipif(platform.system() != "Linux", reason="Native Linux capability probe")
def test_live_linux_capability_probe_remains_prompt_and_audio_free() -> None:
    result = LinuxAIVoiceCapabilityDiscovery().describe()
    assert result["ai"]["prompt_sent"] is False
    assert result["ai"]["inference_started"] is False
    assert result["voice"]["audio_captured"] is False
    assert result["voice"]["speech_input"]["capture_started"] is False
    assert result["voice"]["credential_store"]["credential_read"] is False
