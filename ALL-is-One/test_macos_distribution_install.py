from __future__ import annotations

import hashlib
import importlib.util
import json
import plistlib
from pathlib import Path
import sys

import pytest


PROJECT = Path(__file__).resolve().parents[1]


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _modules():
    recipe = PROJECT / "Distribution" / "Developer-Alpha" / "macOS"
    return (
        _load(recipe / "install.py", "macos_alpha_install"),
        _load(recipe / "verify.py", "macos_alpha_verify"),
        _load(recipe / "build_alpha.py", "macos_alpha_build"),
    )


def _package(root: Path, build: str) -> Path:
    _installer, verifier, builder = _modules()
    app = root / "ALL-is-One.app"
    executable = app / "Contents" / "MacOS" / "ALL-is-One"
    resources = app / "Contents" / "Resources"
    executable.parent.mkdir(parents=True)
    resources.mkdir(parents=True)
    executable.write_text(f"launcher-{build}", encoding="utf-8")
    integrity = resources / "integrity_manifest.json"
    integrity.write_text("{}\n", encoding="utf-8")
    metadata = {
        "schema": "all_is_one_developer_alpha_build.v1",
        "version": "0.1.0",
        "build_identity": build,
        "integrity_manifest_sha256": hashlib.sha256(integrity.read_bytes()).hexdigest(),
        "source_linked": True,
        "source_revision": None,
        "lifecycle_evidence_included": False,
    }
    with (app / "Contents" / "Info.plist").open("wb") as stream:
        plistlib.dump({"CFBundleShortVersionString": "0.1.0", "ALLIsOneBuildIdentity": build}, stream)
    (resources / "build-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (resources / "developer-source-root.txt").write_text(str(PROJECT / "ALL-is-One"), encoding="utf-8")
    (root / "build-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (root / "release-manifest.json").write_text(
        json.dumps({"schema": "all_is_one_developer_alpha_release.v1", "platform": "macOS"}), encoding="utf-8"
    )
    for name in ("install.py", "verify.py", "install.sh", "uninstall.sh"):
        (root / name).write_text("# package helper\n", encoding="utf-8")
    builder._write_checksums(root)
    assert verifier.verify_distribution(root) == ()
    return root


def _paths(tmp_path: Path) -> dict[str, object]:
    return {
        "applications_root": tmp_path / "Applications",
        "state_root": tmp_path / "Installer-State",
        "user_data_root": tmp_path / "User-Data",
        "trash_root": tmp_path / "Trash",
        "allow_temporary": True,
    }


def test_macos_install_update_rollback_and_uninstall_preserve_user_data(tmp_path: Path, monkeypatch) -> None:
    installer, _verifier, _builder = _modules()
    monkeypatch.setattr(installer, "require_macos", lambda: None)
    first = _package(tmp_path / "first", "0.1.0+integrity.first")
    second = _package(tmp_path / "second", "0.1.0+integrity.second")
    paths = _paths(tmp_path)
    user_data = Path(paths["user_data_root"]) / "preferences.json"
    user_data.parent.mkdir(parents=True)
    user_data.write_text('{"keep": true}\n', encoding="utf-8")

    installed = installer.install_distribution(first, **paths)
    assert installed["status"] == "verified"
    with pytest.raises(FileExistsError, match="--replace"):
        installer.install_distribution(second, **paths)
    updated = installer.install_distribution(second, replace=True, **paths)
    assert updated["current_build"] != installed["current_build"]
    assert updated["previous_build"] == installed["current_build"]
    rolled = installer.rollback_installation(**paths)
    assert rolled["current_build"] == installed["current_build"]
    removed = installer.uninstall_distribution(**paths)
    assert removed["status"] == "uninstalled"
    assert removed["user_data_preserved"] is True
    assert user_data.read_text(encoding="utf-8") == '{"keep": true}\n'
    assert Path(removed["trashed_application"]).is_dir()
    assert Path(removed["trashed_install_state"]).is_dir()


def test_macos_uninstall_fails_closed_when_application_was_modified(tmp_path: Path, monkeypatch) -> None:
    installer, _verifier, _builder = _modules()
    monkeypatch.setattr(installer, "require_macos", lambda: None)
    package = _package(tmp_path / "package", "0.1.0+integrity.tamper")
    paths = _paths(tmp_path)
    installer.install_distribution(package, **paths)
    application = Path(paths["applications_root"]) / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One"
    application.write_text("foreign", encoding="utf-8")
    with pytest.raises(RuntimeError, match="unverified or modified"):
        installer.uninstall_distribution(**paths)
