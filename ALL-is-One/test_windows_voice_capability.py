from Core.operation_contract import OperationContractCatalog, OperationRequest
from Platform.speech_capability import speech_capability_snapshot
from Platform.Windows.voice_discovery import WindowsVoiceDiscovery


def _voices():
    return (
        {"token_id": "HKEY\\Tunde", "name": "Tünde", "language": "40e"},
        {"token_id": "HKEY\\Arpad", "name": "Árpád", "language": "40e"},
        {"token_id": "HKEY\\Albert", "name": "Albert", "language": "409"},
    )


def _recognizers():
    return ({"token_id": "REC\\HU", "name": "Magyar felismerő", "language": "40e"},)


def test_installed_windows_voices_have_stable_ids_and_unicode_locales() -> None:
    discovered = WindowsVoiceDiscovery(
        voice_records=_voices, recognizer_records=_recognizers,
        microphone_probe=lambda: 1,
        permission_probe=lambda: ("authorized", "authorized"),
        platform_name="Windows",
    ).describe()
    voices = discovered["speech_output"]["voices"]
    assert voices == (
        {"id": "windows:voice:HKEY\\Albert", "name": "Albert", "locale": "en_US"},
        {"id": "windows:voice:HKEY\\Arpad", "name": "Árpád", "locale": "hu_HU"},
        {"id": "windows:voice:HKEY\\Tunde", "name": "Tünde", "locale": "hu_HU"},
    )
    assert discovered["speech_output"]["status"] == "discovered_only"
    assert discovered["speech_output"]["execution_enabled"] is False
    assert discovered["speech_output"]["audio_started"] is False


def test_microphone_and_recognition_discovery_never_prompts_or_captures_audio() -> None:
    calls = []
    discovered = WindowsVoiceDiscovery(
        voice_records=lambda: (), recognizer_records=lambda: calls.append("recognizers") or _recognizers(),
        microphone_probe=lambda: calls.append("microphones") or 2,
        permission_probe=lambda: calls.append("permissions") or ("not_determined", "authorized"),
        platform_name="Windows",
    ).describe()
    speech_input = discovered["speech_input"]
    assert calls == ["recognizers", "microphones", "permissions"]
    assert speech_input["available"] is False
    assert speech_input["status"] == "permission_not_determined"
    assert speech_input["microphone_capture_started"] is False
    assert speech_input["permission_requested"] is False
    assert speech_input["execution_enabled"] is False
    assert discovered["reads_audio_data"] is False
    assert discovered["continuous_listening"] is False
    assert discovered["persistent_voice_sample"] is False
    assert discovered["speaker_identity"] is False


def test_platform_neutral_snapshot_translates_denied_native_facts_without_policy() -> None:
    snapshot = speech_capability_snapshot(
        platform_id="windows", voices=(), microphone_available=True,
        microphone_authorization="denied", recognition_available=True,
        recognition_authorization="authorized", recognition_locales=("hu_HU",),
    )
    assert snapshot["speech_input"]["status"] == "permission_denied"
    assert snapshot["speech_input"]["available"] is False
    assert snapshot["speech_input_permission"]["available"] is False
    assert snapshot["future_routes"]["tts"]["execution_enabled"] is False
    assert snapshot["future_routes"]["dictation_once"]["execution_enabled"] is False


def test_future_windows_tts_and_dictation_use_existing_bounded_contract_shapes() -> None:
    catalog = OperationContractCatalog()
    hungarian_text = "Árvíztűrő tükörfúrógép — ő, ű, Í, Ó, Ő, Ú, Ű"
    tts_request = OperationRequest(
        "windows.speech.read_text", "test", {
            "voice_name": "Tünde", "text": hungarian_text,
            "rate": "175", "pitch": "50", "volume": "80",
        }
    )
    tts, tts_capability = catalog.resolve(tts_request)
    dictation, input_capability = catalog.resolve(OperationRequest(
        "windows.speech.transcribe_once", "test", {"locale": "hu_HU"}
    ))
    assert tts.kind.value == "speak" and tts_capability == "speech_output"
    assert tts_request.parameters["text"] == hungarian_text
    assert dictation.kind.value == "modify" and input_capability == "speech_input"


def test_windows_voice_discovery_has_platform_guard() -> None:
    discovery = WindowsVoiceDiscovery(
        voice_records=lambda: (), recognizer_records=lambda: (), microphone_probe=lambda: 0,
        permission_probe=lambda: ("unknown", "unknown"), platform_name="Darwin",
    )
    try:
        discovery.describe()
    except RuntimeError as error:
        assert "only on Windows" in str(error)
    else:
        raise AssertionError("Windows voice discovery ran on another platform.")
