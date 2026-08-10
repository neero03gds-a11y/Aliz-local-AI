from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path

import pytest

from Development.Alpha.release_channels import (
    AlphaReleaseChannel,
    AlphaReleaseChannelRegistry,
)


DIGEST_A = "a" * 64
DIGEST_B = "b" * 64


def _preflight(build_identity: str, *, ready: bool = True) -> dict[str, object]:
    return {
        "schema": "developer_alpha_candidate_preflight.v1",
        "preflight_ready": ready,
        "build_identity": build_identity,
        "personal_acceptance_required": True,
    }


def test_registry_rejects_an_unverified_candidate(tmp_path: Path) -> None:
    registry = AlphaReleaseChannelRegistry(tmp_path / "channels.json")

    with pytest.raises(ValueError, match="verified Alpha candidate"):
        registry.register_verified_candidate(
            distribution_path=tmp_path / "candidate",
            preflight_report=_preflight("alpha-a", ready=False),
            integrity_manifest_sha256=DIGEST_A,
        )


def test_candidate_persists_without_installation_or_acceptance(tmp_path: Path) -> None:
    state_file = tmp_path / "state" / "channels.json"
    distribution = (tmp_path / "candidate").resolve()
    registry = AlphaReleaseChannelRegistry(state_file)

    candidate = registry.register_verified_candidate(
        distribution_path=distribution,
        preflight_report=_preflight("alpha-a"),
        integrity_manifest_sha256=DIGEST_A,
        recorded_at=datetime(2026, 8, 10, tzinfo=timezone.utc),
    )

    assert candidate.personally_accepted is False
    assert distribution.exists() is False
    restored = AlphaReleaseChannelRegistry(state_file)
    assert restored.get(AlphaReleaseChannel.ALPHA_CANDIDATE) == candidate
    assert restored.get(AlphaReleaseChannel.ALPHA_CURRENT) is None
    assert state_file.stat().st_mode & 0o777 == 0o600


def test_personal_acceptance_promotes_candidate_and_keeps_previous_current(tmp_path: Path) -> None:
    registry = AlphaReleaseChannelRegistry(tmp_path / "channels.json")
    first = registry.register_verified_candidate(
        distribution_path=tmp_path / "alpha-a",
        preflight_report=_preflight("alpha-a"),
        integrity_manifest_sha256=DIGEST_A,
    )
    with pytest.raises(PermissionError, match="Personal acceptance"):
        registry.accept_candidate(build_identity=first.build_identity, personally_accepted=False)

    accepted_first = registry.accept_candidate(
        build_identity=first.build_identity, personally_accepted=True
    )
    assert accepted_first.personally_accepted is True
    assert registry.rollback_reference() is None

    second = registry.register_verified_candidate(
        distribution_path=tmp_path / "alpha-b",
        preflight_report=_preflight("alpha-b"),
        integrity_manifest_sha256=DIGEST_B,
    )
    registry.accept_candidate(build_identity=second.build_identity, personally_accepted=True)

    assert registry.get(AlphaReleaseChannel.ALPHA_CURRENT).build_identity == "alpha-b"
    assert registry.rollback_reference() == accepted_first
    assert registry.get(AlphaReleaseChannel.ALPHA_CANDIDATE) is None


def test_registry_rejects_corrupt_or_unknown_state(tmp_path: Path) -> None:
    state_file = tmp_path / "channels.json"
    state_file.write_text("not-json", encoding="utf-8")
    with pytest.raises(ValueError, match="unreadable"):
        AlphaReleaseChannelRegistry(state_file)

    state_file.write_text(
        json.dumps({"schema": "developer_alpha_release_channels.v1", "channels": {"future": {}}}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Unsupported Developer Alpha release channel"):
        AlphaReleaseChannelRegistry(state_file)
