"""Read-only Windows platform-authenticator readiness discovery."""

from __future__ import annotations

import ctypes
import platform
from collections.abc import Callable
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping


class WindowsFreshAuthenticationReadiness(StrEnum):
    READY = "ready"
    UNAVAILABLE = "unavailable"
    UNSUPPORTED = "unsupported"
    ERROR = "error"


class WindowsFreshAuthenticationDiscovery:
    """Report WebAuthn platform-verifier readiness without opening UI or reading identity."""

    def __init__(self, *, probe: Callable[[], bool] | None = None,
                 platform_name: str | None = None) -> None:
        self._probe = probe or self._native_probe
        self._platform_name = platform_name or platform.system()

    def discover(self) -> Mapping[str, object]:
        if self._platform_name != "Windows":
            readiness = WindowsFreshAuthenticationReadiness.UNSUPPORTED
            reason = "Windows fresh-authentication discovery is available only on Windows."
        else:
            try:
                available = self._probe()
            except (OSError, RuntimeError):
                readiness = WindowsFreshAuthenticationReadiness.ERROR
                reason = "Windows could not report platform-authenticator readiness."
            else:
                readiness = (
                    WindowsFreshAuthenticationReadiness.READY
                    if available else WindowsFreshAuthenticationReadiness.UNAVAILABLE
                )
                reason = (
                    "A Windows user-verifying platform authenticator is available."
                    if available else
                    "No Windows user-verifying platform authenticator is currently available."
                )
        return MappingProxyType({
            "platform_id": "windows",
            "authenticator": "windows_user_verifying_platform_authenticator",
            "authenticator_present": readiness is WindowsFreshAuthenticationReadiness.READY,
            "readiness": readiness.value,
            "status": "discovered_only",
            "execution_enabled": False,
            "native_source": "WebAuthNIsUserVerifyingPlatformAuthenticatorAvailable",
            "can_request_confirmation": False,
            "native_ui_started": False,
            "reads_credential_data": False,
            "reads_password": False,
            "reads_account_data": False,
            "reads_biometric_data": False,
            "reason": reason,
        })

    @staticmethod
    def _native_probe() -> bool:
        library = ctypes.WinDLL("webauthn.dll", use_last_error=True)
        probe = library.WebAuthNIsUserVerifyingPlatformAuthenticatorAvailable
        probe.argtypes = [ctypes.POINTER(ctypes.c_int)]
        probe.restype = ctypes.c_long
        available = ctypes.c_int()
        result = probe(ctypes.byref(available))
        if result != 0:
            raise OSError(result, "Windows WebAuthn readiness discovery failed.")
        return bool(available.value)
