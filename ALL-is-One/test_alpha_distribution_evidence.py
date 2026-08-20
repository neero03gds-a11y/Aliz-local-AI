import json
from datetime import datetime, timezone

from Development.Alpha.distribution_evidence import (
    AlphaDistributionEvidenceCodec,
    REQUIRED_CHECKS,
)
from main import _alpha_distribution_verification


NOW = datetime(2026, 8, 20, 16, 0, tzinfo=timezone.utc)


def _artifact(platform: str = "Darwin"):
    return AlphaDistributionEvidenceCodec.create(
        platform=platform,
        build_identity="alpha+sha.123",
        source_revision="1234567",
        generated_at=NOW,
        evidence_ids={check: f"gate:{check}:run-7" for check in REQUIRED_CHECKS},
    )


def test_distribution_artifact_roundtrip_yields_composer_shape(tmp_path) -> None:
    path = tmp_path / "distribution-evidence.json"
    AlphaDistributionEvidenceCodec.write(path, _artifact())
    loaded = AlphaDistributionEvidenceCodec.load(
        path,
        expected_platform="Darwin",
        expected_build_identity="alpha+sha.123",
        expected_source_revision="1234567",
    )
    snapshot = loaded.verified_snapshot()
    assert snapshot["candidate_preflight"]["release_integrity_difference_count"] == 0
    assert snapshot["installation_verification"] == {
        "schema": "all_is_one_macos_install_verification.v1",
        "status": "verified",
    }
    assert snapshot["rollback_verified"] is True


def test_distribution_artifact_is_platform_bound(tmp_path) -> None:
    path = tmp_path / "distribution-evidence.json"
    AlphaDistributionEvidenceCodec.write(path, _artifact("Linux"))
    try:
        AlphaDistributionEvidenceCodec.load(
            path,
            expected_platform="Darwin",
            expected_build_identity="alpha+sha.123",
            expected_source_revision="1234567",
        )
    except ValueError as error:
        assert "binding mismatch" in str(error)
    else:
        raise AssertionError("Cross-platform Distribution evidence was accepted.")


def test_distribution_artifact_rejects_tampering(tmp_path) -> None:
    path = tmp_path / "distribution-evidence.json"
    AlphaDistributionEvidenceCodec.write(path, _artifact())
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["checks"][2]["evidence_id"] = "forged"
    path.write_text(json.dumps(payload), encoding="utf-8")
    try:
        AlphaDistributionEvidenceCodec.load(
            path,
            expected_platform="Darwin",
            expected_build_identity="alpha+sha.123",
            expected_source_revision="1234567",
        )
    except ValueError as error:
        assert "digest mismatch" in str(error)
    else:
        raise AssertionError("Tampered Distribution evidence was accepted.")


def test_distribution_artifact_requires_every_exact_check() -> None:
    evidence = {check: f"run:{check}" for check in REQUIRED_CHECKS[:-1]}
    try:
        AlphaDistributionEvidenceCodec.create(
            platform="Darwin",
            build_identity="alpha+sha.123",
            source_revision="1234567",
            generated_at=NOW,
            evidence_ids=evidence,
        )
    except ValueError as error:
        assert "non-empty" in str(error)
    else:
        raise AssertionError("Incomplete Distribution evidence was accepted.")


def test_runtime_distribution_loader_requires_exact_environment_binding(
    tmp_path, monkeypatch
) -> None:
    path = tmp_path / "distribution-evidence.json"
    AlphaDistributionEvidenceCodec.write(path, _artifact())
    monkeypatch.setenv("ALL_IS_ONE_DISTRIBUTION_EVIDENCE", str(path))
    monkeypatch.setenv("ALL_IS_ONE_BUILD_IDENTITY", "alpha+sha.123")
    monkeypatch.setenv("ALL_IS_ONE_SOURCE_REVISION", "1234567")
    monkeypatch.setattr("main.platform.system", lambda: "Darwin")
    assert _alpha_distribution_verification()["user_data_preserved"] is True

    monkeypatch.setattr("main.platform.system", lambda: "Linux")
    assert _alpha_distribution_verification() == {}
