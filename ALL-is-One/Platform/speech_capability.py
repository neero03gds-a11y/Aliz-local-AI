"""Platform-neutral translation of read-only native speech capability facts."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any


def speech_capability_snapshot(
    *, platform_id: str, voices: Sequence[Mapping[str, str]],
    microphone_available: bool, microphone_authorization: str,
    recognition_available: bool, recognition_authorization: str,
    recognition_locales: Sequence[str],
) -> Mapping[str, Any]:
    """Return content-free facts; availability never grants execution authority."""
    if not platform_id.strip():
        raise ValueError("Speech capability translation requires a platform id.")
    clean_voices = tuple(
        {"id": item["id"], "name": item["name"], "locale": item["locale"]}
        for item in voices
        if all(isinstance(item.get(key), str) and item[key].strip()
               for key in ("id", "name", "locale"))
    )
    clean_locales = tuple(dict.fromkeys(
        locale for locale in recognition_locales if isinstance(locale, str) and locale.strip()
    ))
    input_ready = (
        microphone_available and recognition_available
        and microphone_authorization == "authorized"
        and recognition_authorization == "authorized"
    )
    if input_ready:
        input_status = "ready_for_explicit_integration"
    elif "denied" in {microphone_authorization, recognition_authorization}:
        input_status = "permission_denied"
    elif "not_determined" in {microphone_authorization, recognition_authorization}:
        input_status = "permission_not_determined"
    elif not microphone_available or not recognition_available:
        input_status = "native_capability_unavailable"
    else:
        input_status = "native_status_unknown"
    return {
        "platform_id": platform_id,
        "speech_output": {
            "available": bool(clean_voices), "voices": clean_voices,
            "status": "discovered_only", "execution_enabled": False,
            "permission_requested": False, "audio_started": False,
        },
        "speech_input": {
            "available": input_ready,
            "native_microphone_available": microphone_available,
            "native_recognition_available": recognition_available,
            "microphone_authorization": microphone_authorization,
            "speech_recognition_authorization": recognition_authorization,
            "supported_locales": clean_locales,
            "preferred_locale": "hu_HU",
            "preferred_locale_available": "hu_HU" in clean_locales,
            "status": input_status, "execution_enabled": False,
            "microphone_capture_started": False, "permission_requested": False,
        },
        "speech_input_permission": {
            "available": False, "status": input_status,
            "supported_locales": clean_locales,
            "execution_enabled": False, "permission_requested": False,
        },
        "future_routes": {
            "tts": {
                "operation_contract": f"{platform_id}.speech.read_text",
                "interaction_contract": "speech_review", "execution_enabled": False,
            },
            "dictation_once": {
                "operation_contract": f"{platform_id}.speech.transcribe_once",
                "interaction_contract": "dictation_review", "execution_enabled": False,
            },
        },
        "continuous_listening": False,
        "persistent_voice_sample": False,
        "speaker_identity": False,
        "reads_audio_data": False,
    }
