from __future__ import annotations

import subprocess
from datetime import datetime, timedelta, timezone

import pytest

from Core.Identity.fresh_authentication import FreshPlatformAuthenticationRequest
from Platform.macOS.fresh_authentication import MacOSFreshAuthentication


def _request(*, platform_id: str = "macos", expired: bool = False) -> FreshPlatformAuthenticationRequest:
    now = datetime.now(timezone.utc)
    return FreshPlatformAuthenticationRequest(
        "challenge-1",
        platform_id,
        "owner-1",
        "operation-1",
        "a kijelölt magas kockázatú művelet végrehajtása",
        now - timedelta(minutes=2) if expired else now,
        now - timedelta(seconds=1) if expired else now + timedelta(minutes=2),
    )


def test_native_success_becomes_short_lived_operation_bound_opaque_evidence() -> None:
    commands: list[tuple[str, ...]] = []

    def runner(command: tuple[str, ...]) -> subprocess.CompletedProcess[str]:
        commands.append(command)
        return subprocess.CompletedProcess(command, 0, '{"authenticated":true,"code":"success"}', "")

    evidence = MacOSFreshAuthentication(
        runner=runner,
        swift_binary="/usr/bin/swift",
        platform_name="Darwin",
        evidence_seconds=60,
    ).authenticate(_request())

    assert evidence.platform_id == "macos"
    assert evidence.subject_id == "owner-1"
    assert evidence.operation_id == "operation-1"
    assert evidence.challenge_id == "challenge-1"
    assert evidence.expires_at <= evidence.issued_at + timedelta(seconds=60)
    assert commands[0][0] == "/usr/bin/swift"
    assert "magas kockázatú" in commands[0][2]


@pytest.mark.parametrize(
    "authentication_request,error",
    [
        (_request(platform_id="windows"), ValueError),
        (_request(expired=True), PermissionError),
    ],
)
def test_native_authentication_rejects_wrong_platform_or_expired_request(authentication_request, error) -> None:
    service = MacOSFreshAuthentication(
        runner=lambda command: subprocess.CompletedProcess(command, 0, "{}", ""),
        swift_binary="/usr/bin/swift",
        platform_name="Darwin",
    )
    with pytest.raises(error):
        service.authenticate(authentication_request)


def test_native_failure_never_produces_evidence() -> None:
    service = MacOSFreshAuthentication(
        runner=lambda command: subprocess.CompletedProcess(
            command, 0, '{"authenticated":false,"code":"authentication_failed"}', ""
        ),
        swift_binary="/usr/bin/swift",
        platform_name="Darwin",
    )
    with pytest.raises(PermissionError, match="authentication_failed"):
        service.authenticate(_request())


def test_native_authentication_is_not_executable_on_another_platform() -> None:
    service = MacOSFreshAuthentication(
        runner=lambda command: subprocess.CompletedProcess(command, 0, "{}", ""),
        swift_binary="/usr/bin/swift",
        platform_name="Linux",
    )
    with pytest.raises(RuntimeError, match="only on macOS"):
        service.authenticate(_request())
