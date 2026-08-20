import plistlib
from datetime import datetime, timezone
from pathlib import Path

from Development.Alpha.lifecycle_evidence import AlphaLifecycleEvidenceCodec, REQUIRED_CHECKS
from Installer.macOS.build_developer_alpha import build_bundle


def _source_project(tmp_path: Path) -> Path:
    application = tmp_path / "ALL-is-One"
    (application / ".venv" / "bin").mkdir(parents=True)
    (application / "Development" / "Alpha").mkdir(parents=True)
    (application / ".venv" / "bin" / "python").write_text("", encoding="utf-8")
    (application / "Development" / "Alpha" / "resident.py").write_text("", encoding="utf-8")
    return tmp_path


def test_builder_creates_thin_source_linked_macos_bundle(tmp_path: Path) -> None:
    project = _source_project(tmp_path / "project")
    output = tmp_path / "dist"

    bundle = build_bundle(project, output)

    executable = bundle / "Contents" / "MacOS" / "ALL-is-One"
    plist_path = bundle / "Contents" / "Info.plist"
    source_marker = bundle / "Contents" / "Resources" / "developer-source-root.txt"
    assert executable.is_file() and executable.stat().st_mode & 0o111
    assert f'cd "{project / "ALL-is-One"}"' in executable.read_text(encoding="utf-8")
    assert "Development.Alpha.resident run" in executable.read_text(encoding="utf-8")
    with plist_path.open("rb") as stream:
        plist = plistlib.load(stream)
    assert plist["CFBundleIdentifier"] == "local.all-is-one.developer-alpha"
    assert "CFBundleIconFile" not in plist
    assert source_marker.read_text(encoding="utf-8").strip() == str(project / "ALL-is-One")


def test_builder_records_release_identity_in_info_plist(tmp_path: Path) -> None:
    project = _source_project(tmp_path / "project")
    bundle = build_bundle(
        project,
        tmp_path / "dist",
        version="0.2.0",
        build_identity="0.2.0+integrity.abc123",
        source_revision="commit-123",
    )

    with (bundle / "Contents" / "Info.plist").open("rb") as stream:
        plist = plistlib.load(stream)
    assert plist["CFBundleShortVersionString"] == "0.2.0"
    assert plist["ALLIsOneBuildIdentity"] == "0.2.0+integrity.abc123"
    assert plist["ALLIsOneSourceRevision"] == "commit-123"
    launcher = bundle / "Contents" / "MacOS" / "ALL-is-One"
    assert 'ALL_IS_ONE_BUILD_IDENTITY="0.2.0+integrity.abc123"' in launcher.read_text(
        encoding="utf-8"
    )
    assert 'ALL_IS_ONE_SOURCE_REVISION="commit-123"' in launcher.read_text(encoding="utf-8")


def test_builder_requires_explicit_replace(tmp_path: Path) -> None:
    project = _source_project(tmp_path / "project")
    output = tmp_path / "dist"
    first = build_bundle(project, output)
    marker = first / "Contents" / "Resources" / "keep.txt"
    marker.write_text("old", encoding="utf-8")

    try:
        build_bundle(project, output)
    except FileExistsError:
        pass
    else:
        raise AssertionError("Existing Alpha bundle must need explicit replacement.")
    assert marker.is_file()

    rebuilt = build_bundle(project, output, replace=True)
    assert rebuilt.is_dir()
    assert not marker.exists()


def test_builder_embeds_and_exports_verified_lifecycle_evidence(tmp_path: Path) -> None:
    project = _source_project(tmp_path / "project")
    evidence = tmp_path / "lifecycle.json"
    artifact = AlphaLifecycleEvidenceCodec.create(
        build_identity="alpha+integrity.123",
        source_revision="commit-123",
        generated_at=datetime(2026, 8, 20, 18, 0, tzinfo=timezone.utc),
        evidence_ids={check: f"pytest:{check}" for check in REQUIRED_CHECKS},
    )
    AlphaLifecycleEvidenceCodec.write(evidence, artifact)

    bundle = build_bundle(
        project,
        tmp_path / "dist",
        build_identity=artifact.build_identity,
        source_revision=artifact.source_revision,
        lifecycle_evidence=evidence,
    )

    bundled = bundle / "Contents" / "Resources" / "lifecycle-evidence.json"
    assert bundled.read_bytes() == evidence.read_bytes()
    launcher = (bundle / "Contents" / "MacOS" / "ALL-is-One").read_text(encoding="utf-8")
    assert "ALL_IS_ONE_LIFECYCLE_EVIDENCE" in launcher
    assert "Contents/Resources" not in launcher


def test_builder_rejects_shell_unsafe_release_identity(tmp_path: Path) -> None:
    project = _source_project(tmp_path / "project")
    for arguments in (
        {"build_identity": 'alpha"; touch /tmp/forged'},
        {"source_revision": "commit\nexport FORGED=1"},
    ):
        try:
            build_bundle(project, tmp_path / "dist", **arguments)
        except ValueError as error:
            assert "unsafe" in str(error)
        else:
            raise AssertionError("Unsafe release identity reached the launcher.")
