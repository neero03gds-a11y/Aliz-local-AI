from __future__ import annotations

from Platform.macOS.voice_discovery import MacOSVoiceDiscovery


def test_voice_discovery_reports_only_non_executing_capability_facts() -> None:
    discovered = MacOSVoiceDiscovery(
        path_exists=lambda path: path.name == "say",
        runner=lambda _command: (
            "Tünde               hu_HU    # Üdvözlöm! A nevem Tünde.\n"
            "Tünde (Enhanced)    hu_HU    # Üdvözlöm! A nevem Tünde.\n"
            "Tünde (Premium)     hu_HU    # Üdvözlöm! A nevem Tünde.\n"
        ),
    ).describe()

    assert discovered["speech_output"] == {
        "available": True,
        "native_command": "/usr/bin/say",
        "voices": (
            {"name": "Tünde", "locale": "hu_HU", "sample": "Üdvözlöm! A nevem Tünde."},
            {"name": "Tünde (Enhanced)", "locale": "hu_HU", "sample": "Üdvözlöm! A nevem Tünde."},
            {"name": "Tünde (Premium)", "locale": "hu_HU", "sample": "Üdvözlöm! A nevem Tünde."},
        ),
        "default_voice": {
            "selection": "preferred_local_voice",
            "name": "Tünde (Premium)",
            "source": "all_is_one_default",
        },
        "status": "discovered_only",
        "permission_requested": False,
    }
    assert discovered["speech_input"]["available"] is False
    assert discovered["speech_input"]["native_framework_available"] is False
    assert discovered["speech_input"]["microphone_capture_started"] is False
    assert discovered["continuous_listening"] is False


def test_voice_discovery_ignores_invalid_catalog_lines_and_bounds_results() -> None:
    discovery = MacOSVoiceDiscovery(
        runner=lambda _command: "invalid\nAlbert              en_US    # Hello! My name is Albert.\n"
    )

    assert discovery.list_voices(maximum_results=1) == (
        {"name": "Albert", "locale": "en_US", "sample": "Hello! My name is Albert."},
    )


def test_voice_discovery_falls_back_when_the_preferred_voice_is_not_installed() -> None:
    discovered = MacOSVoiceDiscovery(
        path_exists=lambda path: path.name == "say",
        runner=lambda _command: "Albert              en_US    # Hello! My name is Albert.\n",
    ).describe()

    assert discovered["speech_output"]["default_voice"] == {
        "selection": "system_default",
        "name": None,
        "source": "macos",
    }
