"""Visible macOS LocalAuthentication bridge for one Core-bound challenge."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path
from uuid import uuid4

from Core.Identity.fresh_authentication import (
    FreshPlatformAuthenticationEvidence,
    FreshPlatformAuthenticationRequest,
)


class MacOSFreshAuthentication:
    """Collect only a yes/no native result; never receive a password or biometric."""

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], subprocess.CompletedProcess[str]] | None = None,
        swift_binary: str | None = None,
        platform_name: str | None = None,
        evidence_seconds: int = 120,
    ) -> None:
        if not 1 <= evidence_seconds <= 900:
            raise ValueError("Fresh authentication evidence must last between 1 and 900 seconds.")
        self._runner = runner or self._run
        self._swift_binary = swift_binary if swift_binary is not None else shutil.which("swift")
        self._platform_name = platform_name or platform.system()
        self._evidence_seconds = evidence_seconds

    def authenticate(
        self, request: FreshPlatformAuthenticationRequest
    ) -> FreshPlatformAuthenticationEvidence:
        if self._platform_name != "Darwin":
            raise RuntimeError("Native fresh authentication is available only on macOS.")
        if request.platform_id.casefold() != "macos":
            raise ValueError("The authentication request is not bound to macOS.")
        now = datetime.now(timezone.utc)
        if now >= request.expires_at:
            raise PermissionError("The fresh authentication request has expired.")
        if self._swift_binary is None:
            raise RuntimeError("Swift is unavailable for macOS LocalAuthentication.")
        reason = self._localized_reason(request.purpose)
        completed = self._runner((self._swift_binary, str(self._helper_path()), reason))
        try:
            result = json.loads(completed.stdout)
        except (json.JSONDecodeError, TypeError) as error:
            raise RuntimeError("The native authentication helper returned an invalid result.") from error
        if result.get("authenticated") is not True:
            code = str(result.get("code") or "authentication_failed")
            raise PermissionError(f"Native owner authentication was not completed: {code}.")
        issued_at = datetime.now(timezone.utc)
        expires_at = min(
            request.expires_at,
            issued_at + timedelta(seconds=self._evidence_seconds),
        )
        if expires_at <= issued_at:
            raise PermissionError("The fresh authentication request expired during authentication.")
        return FreshPlatformAuthenticationEvidence(
            "macos",
            request.subject_id,
            str(uuid4()),
            issued_at,
            expires_at,
            request.operation_id,
            request.challenge_id,
        )

    @staticmethod
    def _localized_reason(purpose: str) -> str:
        normalized = " ".join(purpose.split())
        if not normalized or len(normalized) > 180:
            raise ValueError("A clear authentication purpose of at most 180 characters is required.")
        return f"Az ALL-is-One megerősítést kér ehhez: {normalized}"

    @staticmethod
    def _helper_path() -> Path:
        return Path(__file__).with_name("fresh_authentication.swift")

    @staticmethod
    def _run(command: tuple[str, ...]) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            command,
            check=True,
            shell=False,
            capture_output=True,
            text=True,
            timeout=120,
        )
