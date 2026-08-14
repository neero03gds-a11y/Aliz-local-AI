"""Promptless, read-only Windows speech capability discovery."""

from __future__ import annotations

import ctypes
import locale
import platform
from collections.abc import Callable, Iterable, Mapping
from typing import Any

from Platform.speech_capability import speech_capability_snapshot


class WindowsVoiceDiscovery:
    """Read installed voice/recognizer metadata and microphone readiness only."""

    def __init__(
        self, *, voice_records: Callable[[], Iterable[Mapping[str, Any]]] | None = None,
        recognizer_records: Callable[[], Iterable[Mapping[str, Any]]] | None = None,
        microphone_probe: Callable[[], int] | None = None,
        permission_probe: Callable[[], tuple[str, str]] | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._platform_name = platform_name or platform.system()
        self._voice_records = voice_records or self._native_voice_records
        self._recognizer_records = recognizer_records or self._native_recognizer_records
        self._microphone_probe = microphone_probe or self._native_microphone_count
        self._permission_probe = permission_probe or self._native_permissions

    def describe(self) -> Mapping[str, Any]:
        if self._platform_name != "Windows":
            raise RuntimeError("Windows voice discovery can run only on Windows.")
        voices = self._normalize_records(self._voice_records(), kind="voice")
        recognizers = self._normalize_records(self._recognizer_records(), kind="recognizer")
        try:
            microphone_count = max(0, int(self._microphone_probe()))
        except (OSError, TypeError, ValueError):
            microphone_count = 0
        try:
            microphone_authorization, recognition_authorization = self._permission_probe()
        except OSError:
            microphone_authorization, recognition_authorization = "unknown", "unknown"
        return speech_capability_snapshot(
            platform_id="windows", voices=voices,
            microphone_available=microphone_count > 0,
            microphone_authorization=microphone_authorization,
            recognition_available=bool(recognizers),
            recognition_authorization=recognition_authorization,
            recognition_locales=tuple(item["locale"] for item in recognizers),
        )

    @classmethod
    def _normalize_records(
        cls, records: Iterable[Mapping[str, Any]], *, kind: str
    ) -> tuple[dict[str, str], ...]:
        catalog: dict[str, dict[str, str]] = {}
        for record in records:
            token = record.get("token_id")
            name = record.get("name")
            language = record.get("language")
            if not all(isinstance(value, str) and value.strip()
                       for value in (token, name, language)):
                continue
            stable_id = f"windows:{kind}:{token.strip()}"
            catalog.setdefault(stable_id, {
                "id": stable_id, "name": name.strip(),
                "locale": cls._locale_from_language(language),
            })
        return tuple(catalog[key] for key in sorted(catalog, key=str.casefold))

    @staticmethod
    def _locale_from_language(value: str) -> str:
        first = value.split(";", 1)[0].strip()
        try:
            return locale.windows_locale[int(first, 16)]
        except (KeyError, ValueError):
            return first or "und"

    @classmethod
    def _native_voice_records(cls) -> tuple[dict[str, Any], ...]:
        return cls._registry_token_records((
            r"SOFTWARE\Microsoft\Speech_OneCore\Voices\Tokens",
            r"SOFTWARE\Microsoft\Speech\Voices\Tokens",
        ))

    @classmethod
    def _native_recognizer_records(cls) -> tuple[dict[str, Any], ...]:
        return cls._registry_token_records((
            r"SOFTWARE\Microsoft\Speech_OneCore\Recognizers\Tokens",
            r"SOFTWARE\Microsoft\Speech\Recognizers\Tokens",
        ))

    @staticmethod
    def _registry_token_records(paths: tuple[str, ...]) -> tuple[dict[str, Any], ...]:
        import winreg
        records: list[dict[str, Any]] = []
        for path in paths:
            try:
                root = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_READ)
            except OSError:
                continue
            with root:
                index = 0
                while True:
                    try:
                        token = winreg.EnumKey(root, index)
                    except OSError:
                        break
                    index += 1
                    try:
                        child = winreg.OpenKey(root, token)
                    except OSError:
                        continue
                    with child:
                        try:
                            name = winreg.QueryValueEx(child, "")[0]
                        except OSError:
                            name = token
                        try:
                            attributes = winreg.OpenKey(child, "Attributes")
                            with attributes:
                                language = winreg.QueryValueEx(attributes, "Language")[0]
                        except OSError:
                            language = "und"
                        records.append({"token_id": f"{path}\\{token}",
                                        "name": name, "language": language})
        return tuple(records)

    @staticmethod
    def _native_microphone_count() -> int:
        winmm = ctypes.WinDLL("winmm", use_last_error=True)
        winmm.waveInGetNumDevs.argtypes = []
        winmm.waveInGetNumDevs.restype = ctypes.c_uint
        return int(winmm.waveInGetNumDevs())

    @staticmethod
    def _native_permissions() -> tuple[str, str]:
        import winreg
        microphone = WindowsVoiceDiscovery._registry_permission(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\CapabilityAccessManager\ConsentStore\microphone",
            "Value",
        )
        recognition = WindowsVoiceDiscovery._registry_permission(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Speech_OneCore\Settings\OnlineSpeechPrivacy",
            "HasAccepted",
        )
        return microphone, recognition

    @staticmethod
    def _registry_permission(hive: Any, path: str, field: str) -> str:
        import winreg
        try:
            key = winreg.OpenKey(hive, path, 0, winreg.KEY_READ)
            with key:
                value = winreg.QueryValueEx(key, field)[0]
        except OSError:
            return "not_determined"
        if value in ("Allow", 1):
            return "authorized"
        if value in ("Deny", 0):
            return "denied"
        return "unknown"
