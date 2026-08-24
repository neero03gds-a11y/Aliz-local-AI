import json
from datetime import datetime, timezone

from Development.Alpha.lifecycle_evidence import (
    AlphaLifecycleEvidenceCodec,
    REQUIRED_CHECKS,
)
from main import _alpha_lifecycle_verification


NOW = datetime(2026, 8, 20, 15, 0, tzinfo=timezone.utc)


def _artifact():
    return AlphaLifecycleEvidenceCodec.create(
        build_identity="alpha+sha.123",
        source_revision="1234567",
        generated_at=NOW,
        evidence_ids={check: f"pytest:{check}:run-42" for check in REQUIRED_CHECKS},
    )


def test_lifecycle_artifact_roundtrip_is_exact_and_payload_free(tmp_path) -> None:
    path = tmp_path / "lifecycle-evidence.json"
    AlphaLifecycleEvidenceCodec.write(path, _artifact())
    loaded = AlphaLifecycleEvidenceCodec.load(
        path,
        expected_build_identity="alpha+sha.123",
        expected_source_revision="1234567",
    )
    assert loaded.verified_snapshot() == {check: True for check in REQUIRED_CHECKS}
    assert loaded.describe()["authority"] == "verification_only_no_runtime_control"
    assert "command" not in json.dumps(loaded.describe()).casefold()


def test_lifecycle_artifact_rejects_tampering(tmp_path) -> None:
    path = tmp_path / "lifecycle-evidence.json"
    AlphaLifecycleEvidenceCodec.write(path, _artifact())
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["proofs"][0]["evidence_id"] = "forged"
    path.write_text(json.dumps(payload), encoding="utf-8")
    try:
        AlphaLifecycleEvidenceCodec.load(
            path,
            expected_build_identity="alpha+sha.123",
            expected_source_revision="1234567",
        )
    except ValueError as error:
        assert "digest mismatch" in str(error)
    else:
        raise AssertionError("Tampered lifecycle evidence was accepted.")


def test_lifecycle_artifact_rejects_another_build_or_revision(tmp_path) -> None:
    path = tmp_path / "lifecycle-evidence.json"
    AlphaLifecycleEvidenceCodec.write(path, _artifact())
    for build, revision in (("other", "1234567"), ("alpha+sha.123", "other")):
        try:
            AlphaLifecycleEvidenceCodec.load(
                path,
                expected_build_identity=build,
                expected_source_revision=revision,
            )
        except ValueError as error:
            assert "another" in str(error)
        else:
            raise AssertionError("Mismatched lifecycle evidence was accepted.")


def test_lifecycle_artifact_requires_all_exact_verified_checks() -> None:
    incomplete = {check: f"run:{check}" for check in REQUIRED_CHECKS[:-1]}
    try:
        AlphaLifecycleEvidenceCodec.create(
            build_identity="alpha+sha.123",
            source_revision="1234567",
            generated_at=NOW,
            evidence_ids=incomplete,
        )
    except ValueError as error:
        assert "identity" in str(error)
    else:
        raise AssertionError("Incomplete lifecycle proof set was accepted.")


def test_runtime_loader_requires_all_three_exact_bindings(tmp_path, monkeypatch) -> None:
    path = tmp_path / "lifecycle-evidence.json"
    AlphaLifecycleEvidenceCodec.write(path, _artifact())
    monkeypatch.setenv("ALL_IS_ONE_LIFECYCLE_EVIDENCE", str(path))
    monkeypatch.setenv("ALL_IS_ONE_BUILD_IDENTITY", "alpha+sha.123")
    monkeypatch.setenv("ALL_IS_ONE_SOURCE_REVISION", "1234567")
    assert _alpha_lifecycle_verification() == {check: True for check in REQUIRED_CHECKS}

    monkeypatch.setenv("ALL_IS_ONE_SOURCE_REVISION", "wrong")
    assert _alpha_lifecycle_verification() == {}
