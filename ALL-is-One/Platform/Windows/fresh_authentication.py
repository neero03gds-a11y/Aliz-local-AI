"""Windows fresh-authentication contract without credential handling."""

from __future__ import annotations

import platform
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from uuid import uuid4

from Core.Identity.fresh_authentication import (
    FreshPlatformAuthenticationEvidence, FreshPlatformAuthenticationRequest,
)


class WindowsFreshAuthentication:
    """Translate only a native verifier's yes/no result into opaque evidence.

    The default deliberately reports unavailable until a reviewed native
    Windows Hello consent bridge exists. It never falls back to credential UI.
    """

    def __init__(self, *, verifier: Callable[[str], bool] | None = None,
                 platform_name: str | None = None, evidence_seconds: int = 120) -> None:
        if not 1 <= evidence_seconds <= 900:
            raise ValueError("Fresh authentication evidence must last between 1 and 900 seconds.")
        self._verifier = verifier
        self._platform_name = platform_name or platform.system()
        self._evidence_seconds = evidence_seconds

    def authenticate(
        self, request: FreshPlatformAuthenticationRequest
    ) -> FreshPlatformAuthenticationEvidence:
        if self._platform_name != "Windows":
            raise RuntimeError("Native fresh authentication is available only on Windows.")
        if request.platform_id.casefold() != "windows":
            raise ValueError("The authentication request is not bound to Windows.")
        now = datetime.now(timezone.utc)
        if now >= request.expires_at:
            raise PermissionError("The fresh authentication request has expired.")
        if self._verifier is None:
            raise RuntimeError(
                "Windows authentication readiness is known, but a credential-free native "
                "consent bridge is not yet available."
            )
        purpose = " ".join(request.purpose.split())
        if not purpose or len(purpose) > 180:
            raise ValueError("A clear authentication purpose of at most 180 characters is required.")
        if self._verifier(f"Az ALL-is-One megerősítést kér ehhez: {purpose}") is not True:
            raise PermissionError("Native owner authentication was denied or not completed.")
        issued_at = datetime.now(timezone.utc)
        expires_at = min(request.expires_at,
                         issued_at + timedelta(seconds=self._evidence_seconds))
        if expires_at <= issued_at:
            raise PermissionError("The fresh authentication request expired during authentication.")
        return FreshPlatformAuthenticationEvidence(
            "windows", request.subject_id, str(uuid4()), issued_at, expires_at,
            request.operation_id, request.challenge_id,
        )
