from __future__ import annotations

from datetime import datetime, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from Development.Alpha.release_channels import AlphaReleaseChannelRegistry


def _module(project_root: Path):
    path = project_root / "Distribution" / "Developer-Alpha" / "promote_candidate.py"
    spec = spec_from_file_location("alpha_candidate_promotion", path)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _register(state_file: Path, build_identity: str, digest: str) -> None:
    AlphaReleaseChannelRegistry(state_file).register_verified_candidate(
        distribution_path=state_file.parent / build_identity,
        preflight_report={
            "schema": "developer_alpha_candidate_preflight.v1",
            "preflight_ready": True,
            "build_identity": build_identity,
        },
        integrity_manifest_sha256=digest,
        recorded_at=datetime(2026, 8, 10, tzinfo=timezone.utc),
    )


def test_promotion_preview_does_not_change_registry(tmp_path: Path) -> None:
    state_file = tmp_path / "channels.json"
    _register(state_file, "alpha-a", "a" * 64)
    before = state_file.read_bytes()

    report = _module(Path(__file__).resolve().parents[1]).prepare_candidate_promotion(
        state_file, build_identity="alpha-a"
    )

    assert report["status"] == "preview"
    assert report["applied"] is False
    assert state_file.read_bytes() == before


def test_promotion_apply_requires_personal_acceptance(tmp_path: Path) -> None:
    state_file = tmp_path / "channels.json"
    _register(state_file, "alpha-a", "a" * 64)

    report = _module(Path(__file__).resolve().parents[1]).prepare_candidate_promotion(
        state_file, build_identity="alpha-a", apply=True
    )

    assert report["status"] == "blocked"
    assert report["reason"] == "personal_acceptance_missing"


def test_promotion_preserves_previous_current_as_last_known_good(tmp_path: Path) -> None:
    state_file = tmp_path / "channels.json"
    module = _module(Path(__file__).resolve().parents[1])
    _register(state_file, "alpha-a", "a" * 64)
    first = module.prepare_candidate_promotion(
        state_file,
        build_identity="alpha-a",
        apply=True,
        personally_accepted=True,
    )
    assert first["status"] == "promoted"
    assert first["last_known_good"] is None

    _register(state_file, "alpha-b", "b" * 64)
    second = module.prepare_candidate_promotion(
        state_file,
        build_identity="alpha-b",
        apply=True,
        personally_accepted=True,
    )

    assert second["alpha_current"]["build_identity"] == "alpha-b"
    assert second["last_known_good"]["build_identity"] == "alpha-a"


def test_promotion_rejects_non_current_candidate(tmp_path: Path) -> None:
    state_file = tmp_path / "channels.json"
    _register(state_file, "alpha-a", "a" * 64)

    report = _module(Path(__file__).resolve().parents[1]).prepare_candidate_promotion(
        state_file,
        build_identity="alpha-other",
        apply=True,
        personally_accepted=True,
    )

    assert report["status"] == "blocked"
    assert report["reason"] == "requested_build_is_not_current_candidate"
