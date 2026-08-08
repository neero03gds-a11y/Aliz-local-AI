import plistlib
from pathlib import Path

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
    )

    with (bundle / "Contents" / "Info.plist").open("rb") as stream:
        plist = plistlib.load(stream)
    assert plist["CFBundleShortVersionString"] == "0.2.0"
    assert plist["ALLIsOneBuildIdentity"] == "0.2.0+integrity.abc123"
    launcher = bundle / "Contents" / "MacOS" / "ALL-is-One"
    assert 'ALL_IS_ONE_BUILD_IDENTITY="0.2.0+integrity.abc123"' in launcher.read_text(
        encoding="utf-8"
    )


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
