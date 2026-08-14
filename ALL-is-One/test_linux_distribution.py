from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import runpy
import shutil
import sys
from pathlib import Path

import pytest

from Development.Alpha.linux_resident import application_state_root


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RECIPE = PROJECT_ROOT / "Distribution" / "Developer-Alpha" / "Linux"


def _load(name: str, path: Path):
    specification = importlib.util.spec_from_file_location(name, path)
    assert specification is not None and specification.loader is not None
    module = importlib.util.module_from_spec(specification)
    sys.modules[name] = module
    specification.loader.exec_module(module)
    return module


def _modules():
    verifier = _load("verify", RECIPE / "verify.py")
    builder = _load("linux_alpha_builder", RECIPE / "build_alpha.py")
    installer = _load("linux_alpha_installer", RECIPE / "install.py")
    launcher = _load("linux_alpha_launcher", RECIPE / "launcher.py")
    return builder, verifier, installer, launcher


def _fixture_project(tmp_path: Path) -> tuple[Path, tuple[str, ...]]:
    project = tmp_path / "project"
    recipe = project / "Distribution" / "Developer-Alpha" / "Linux"
    shutil.copytree(RECIPE, recipe)
    files = {
        "ALL-is-One/main.py": "print('main')\n",
        "ALL-is-One/Core/core.py": "CORE = True\n",
        "ALL-is-One/Development/Alpha/linux_resident.py": "RESIDENT = True\n",
        "ALL-is-One/Development/Alpha/runtime_stack.py": "STACK = True\n",
        "ALL-is-One/Presentation/Dashboard/package.json": "{}\n",
        "Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md": "# Constitution\n",
        "integrity_manifest.json": "{\"format\": \"test\"}\n",
        "requirements.txt": "psutil\n",
    }
    for relative, content in files.items():
        path = project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    icon = project / "ALL-is-One/Presentation/Dashboard/public/all-is-one-icon.png"
    icon.parent.mkdir(parents=True, exist_ok=True)
    icon.write_bytes(b"safe-png-fixture")
    files["ALL-is-One/Presentation/Dashboard/public/all-is-one-icon.png"] = ""
    return project, tuple(files)


def _tree_fingerprint(root: Path) -> tuple[tuple[str, int, str], ...]:
    return tuple(
        (
            path.relative_to(root).as_posix(),
            path.stat().st_mode & 0o777,
            hashlib.sha256(path.read_bytes()).hexdigest(),
        )
        for path in sorted(root.rglob("*"))
        if path.is_file()
    )


def _package(tmp_path: Path, monkeypatch, revision: str = "a" * 40) -> Path:
    builder, _verifier, _installer, _launcher = _modules()
    project, inventory = _fixture_project(tmp_path)
    monkeypatch.setattr(builder, "assert_release_manifest_current", lambda _root: None)
    return builder.build_distribution(
        project,
        output_root=tmp_path / f"package-{revision[0]}",
        source_revision=revision,
        tracked_files=inventory,
    )


def test_linux_staging_is_reproducible_versioned_and_payload_free(tmp_path: Path, monkeypatch) -> None:
    builder, verifier, _installer, _launcher = _modules()
    project, inventory = _fixture_project(tmp_path)
    (project / "ALL-is-One/.env").write_text("API_KEY=must-not-escape", encoding="utf-8")
    (project / "ALL-is-One/runtime-state.json").write_text("user-state", encoding="utf-8")
    monkeypatch.setattr(builder, "assert_release_manifest_current", lambda _root: None)
    first = builder.build_distribution(
        project, output_root=tmp_path / "first", source_revision="a" * 40,
        tracked_files=inventory,
    )
    second = builder.build_distribution(
        project, output_root=tmp_path / "second", source_revision="a" * 40,
        tracked_files=inventory,
    )

    assert verifier.verify_distribution(first) == ()
    assert _tree_fingerprint(first) == _tree_fingerprint(second)
    metadata = json.loads((first / "build-metadata.json").read_text(encoding="utf-8"))
    assert metadata["source_revision"] == "a" * 40
    assert metadata["reproducible"] is True
    assert metadata["runtime_ready"] is False
    assert metadata["runtime_assets_bundled"] is False
    assert metadata["user_data_bundled"] is False
    assert not any(path.name in {".env", "runtime-state.json"} for path in first.rglob("*"))
    assert "/home/" not in (first / "share/applications/org.allisone.DeveloperAlpha.desktop").read_text(encoding="utf-8")


def test_builder_rejects_secret_like_tracked_content(tmp_path: Path, monkeypatch) -> None:
    builder, _verifier, _installer, _launcher = _modules()
    project, inventory = _fixture_project(tmp_path)
    secret = project / "ALL-is-One/Core/local_secret.py"
    secret.write_text("TOKEN = 'sk-abcdefghijklmnopqrstuvwxyz123456'\n", encoding="utf-8")
    monkeypatch.setattr(builder, "assert_release_manifest_current", lambda _root: None)

    with pytest.raises(ValueError, match="Secret-like content"):
        builder.build_distribution(
            project, output_root=tmp_path / "rejected", source_revision="b" * 40,
            tracked_files=inventory + ("ALL-is-One/Core/local_secret.py",),
        )


def test_production_builder_rejects_a_revision_other_than_git_head(tmp_path: Path, monkeypatch) -> None:
    builder, _verifier, _installer, _launcher = _modules()
    project, _inventory = _fixture_project(tmp_path)
    monkeypatch.setattr(builder, "_git_revision", lambda _root: "a" * 40)

    with pytest.raises(ValueError, match="canonical Git HEAD"):
        builder.build_distribution(
            project, output_root=tmp_path / "rejected-revision", source_revision="b" * 40
        )


def test_package_verifier_detects_tampering_and_unlisted_files(tmp_path: Path, monkeypatch) -> None:
    _builder, verifier, _installer, _launcher = _modules()
    package = _package(tmp_path, monkeypatch)
    (package / "runtime/ALL-is-One/main.py").write_text("tampered", encoding="utf-8")
    (package / "foreign.txt").write_text("foreign", encoding="utf-8")
    errors = verifier.verify_distribution(package)

    assert any("Checksum mismatch" in error for error in errors)
    assert any("Unlisted package file" in error for error in errors)


def test_packaged_installer_load_does_not_mutate_the_verified_package(tmp_path: Path, monkeypatch) -> None:
    _builder, verifier, _installer, _launcher = _modules()
    package = _package(tmp_path, monkeypatch)

    previous = list(sys.path)
    sys.path.insert(0, str(package))
    try:
        runpy.run_path(str(package / "install.py"), run_name="linux_package_install_contract")
    finally:
        sys.path[:] = previous

    assert verifier.verify_distribution(package) == ()
    assert not (package / "__pycache__").exists()


def test_user_scope_install_update_rollback_and_uninstall_preserve_data(tmp_path: Path, monkeypatch) -> None:
    _builder, _verifier, installer, _launcher = _modules()
    first = _package(tmp_path / "one", monkeypatch, "a" * 40)
    second = _package(tmp_path / "two", monkeypatch, "b" * 40)
    prefix = tmp_path / "prefix"
    state = tmp_path / "state"
    monkeypatch.setenv("XDG_STATE_HOME", str(state))
    user_data = state / "all-is-one" / "owner-data.json"
    user_data.parent.mkdir(parents=True)
    user_data.write_text("keep", encoding="utf-8")

    installed = installer.install_distribution(
        first, prefix=prefix, allow_temporary=True
    )
    assert installed["status"] == "verified"
    assert installed["runtime_ready"] is False
    assert installed["runtime_reason"] == "external_runtime_prerequisites_required"
    first_build = installed["current_build"]
    updated = installer.install_distribution(
        second, prefix=prefix, replace=True, allow_temporary=True
    )
    assert updated["status"] == "verified"
    assert updated["current_build"] != first_build
    assert updated["previous_build"] == first_build
    rolled_back = installer.rollback_installation(prefix=prefix, allow_temporary=True)
    assert rolled_back["current_build"] == first_build
    assert rolled_back["previous_build"] == updated["current_build"]
    removed = installer.uninstall_distribution(prefix=prefix, allow_temporary=True)

    assert removed["status"] == "uninstalled"
    assert removed["user_data_preserved"] is True
    assert user_data.read_text(encoding="utf-8") == "keep"
    layout = installer.layout_for(prefix, allow_temporary=True)
    assert not layout.product_root.exists()
    assert not layout.launcher.exists()
    assert not layout.desktop.exists()
    assert not layout.icon.exists()


def test_update_requires_explicit_replace_and_uninstall_fails_closed_on_tamper(tmp_path: Path, monkeypatch) -> None:
    _builder, _verifier, installer, _launcher = _modules()
    first = _package(tmp_path / "one", monkeypatch, "a" * 40)
    second = _package(tmp_path / "two", monkeypatch, "b" * 40)
    prefix = tmp_path / "prefix"
    installer.install_distribution(first, prefix=prefix, allow_temporary=True)
    with pytest.raises(FileExistsError, match="--replace"):
        installer.install_distribution(second, prefix=prefix, allow_temporary=True)
    layout = installer.layout_for(prefix, allow_temporary=True)
    layout.desktop.write_text("foreign desktop", encoding="utf-8")

    with pytest.raises(RuntimeError, match="unverified or modified"):
        installer.uninstall_distribution(prefix=prefix, allow_temporary=True)
    assert layout.product_root.exists()


def test_system_prefixes_and_home_root_are_rejected() -> None:
    _builder, _verifier, installer, _launcher = _modules()
    with pytest.raises(PermissionError, match="System"):
        installer.layout_for(Path("/usr/local"))
    with pytest.raises(ValueError, match="dedicated"):
        installer.layout_for(Path.home())
    with pytest.raises(PermissionError, match="user home"):
        installer.layout_for(Path("/srv/all-is-one"))
    with pytest.raises(RuntimeError, match="only on Linux"):
        installer.require_linux("Darwin")


def test_fresh_install_never_overwrites_unmanaged_artifacts(tmp_path: Path, monkeypatch) -> None:
    _builder, _verifier, installer, _launcher = _modules()
    package = _package(tmp_path / "package", monkeypatch)
    prefix = tmp_path / "prefix"
    foreign = prefix / "bin/all-is-one-alpha"
    foreign.parent.mkdir(parents=True)
    foreign.write_text("foreign", encoding="utf-8")

    with pytest.raises(FileExistsError, match="Unmanaged"):
        installer.install_distribution(package, prefix=prefix, allow_temporary=True)
    assert foreign.read_text(encoding="utf-8") == "foreign"


def test_xdg_launcher_is_fixed_and_resolves_only_the_current_release(tmp_path: Path) -> None:
    _builder, _verifier, _installer, launcher = _modules()
    prefix = tmp_path / "prefix"
    source = prefix / "lib/all-is-one/releases/build/runtime/ALL-is-One"
    source.mkdir(parents=True)
    (prefix / "lib/all-is-one/current").symlink_to("releases/build")
    executable = prefix / "bin/all-is-one-alpha"
    executable.parent.mkdir(parents=True)
    executable.write_text("launcher", encoding="utf-8")

    assert launcher.installed_source_root(executable) == source.resolve()
    assert launcher.main(["arbitrary-command"]) == 2


def test_linux_resident_uses_xdg_state_home(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))
    assert application_state_root() == tmp_path / "state" / "all-is-one"
