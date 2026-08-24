import json
import hashlib
import plistlib
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def _distribution_module(project_root: Path):
    path = project_root / "Distribution" / "Developer-Alpha" / "macOS" / "build_alpha.py"
    spec = spec_from_file_location("alpha_distribution_builder", path)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_distribution_recipe_and_manifest_are_consistent() -> None:
    project = Path(__file__).resolve().parents[1]
    recipe = project / "Distribution" / "Developer-Alpha" / "macOS"
    manifest = json.loads((recipe / "release-manifest.json").read_text(encoding="utf-8"))
    assert manifest["version"] == (recipe / "VERSION").read_text(encoding="utf-8").strip()
    assert manifest["runtime"]["initial_surface"] == "widget"
    assert manifest["runtime"]["dashboard_port"] == 3010
    for name in ("build_alpha.py", "verify.py", "verify.sh", "install.py", "install.sh", "uninstall.sh"):
        assert (recipe / name).is_file()


def test_checksum_writer_and_verifier_detect_tampering(tmp_path: Path) -> None:
    project = Path(__file__).resolve().parents[1]
    builder = _distribution_module(project)
    verifier_path = project / "Distribution" / "Developer-Alpha" / "macOS" / "verify.py"
    spec = spec_from_file_location("alpha_distribution_verifier", verifier_path)
    assert spec is not None and spec.loader is not None
    verifier = module_from_spec(spec)
    spec.loader.exec_module(verifier)

    root = tmp_path / "package"
    executable = root / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One"
    resources = root / "ALL-is-One.app" / "Contents" / "Resources"
    executable.parent.mkdir(parents=True)
    resources.mkdir(parents=True)
    executable.write_text("launcher", encoding="utf-8")
    integrity = resources / "integrity_manifest.json"
    integrity.write_text("{}", encoding="utf-8")
    build_identity = "0.1.0+integrity.test"
    metadata = {
        "schema": "all_is_one_developer_alpha_build.v1",
        "version": "0.1.0",
        "build_identity": build_identity,
        "integrity_manifest_sha256": hashlib.sha256(integrity.read_bytes()).hexdigest(),
    }
    with (root / "ALL-is-One.app" / "Contents" / "Info.plist").open("wb") as stream:
        plistlib.dump(
            {
                "CFBundleShortVersionString": "0.1.0",
                "ALLIsOneBuildIdentity": build_identity,
            },
            stream,
        )
    (root / "build-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (resources / "build-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (root / "install.py").write_text("# installer\n", encoding="utf-8")
    (root / "release-manifest.json").write_text(json.dumps({"schema": "all_is_one_developer_alpha_release.v1", "platform": "macOS"}), encoding="utf-8")
    builder._write_checksums(root)
    assert verifier.verify_distribution(root) == ()
    executable.write_text("tampered", encoding="utf-8")
    assert any("Checksum mismatch" in error for error in verifier.verify_distribution(root))


def test_verifier_rejects_mismatched_build_identity(tmp_path: Path) -> None:
    project = Path(__file__).resolve().parents[1]
    verifier_path = project / "Distribution" / "Developer-Alpha" / "macOS" / "verify.py"
    spec = spec_from_file_location("alpha_identity_verifier", verifier_path)
    assert spec is not None and spec.loader is not None
    verifier = module_from_spec(spec)
    spec.loader.exec_module(verifier)

    root = tmp_path / "package"
    resources = root / "ALL-is-One.app" / "Contents" / "Resources"
    executable = root / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One"
    executable.parent.mkdir(parents=True)
    resources.mkdir(parents=True)
    executable.write_text("launcher", encoding="utf-8")
    integrity = resources / "integrity_manifest.json"
    integrity.write_text("{}", encoding="utf-8")
    metadata = {
        "schema": "all_is_one_developer_alpha_build.v1",
        "version": "0.1.0",
        "build_identity": "expected",
        "integrity_manifest_sha256": hashlib.sha256(integrity.read_bytes()).hexdigest(),
    }
    (root / "build-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (resources / "build-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    (root / "release-manifest.json").write_text(
        json.dumps({"schema": "all_is_one_developer_alpha_release.v1", "platform": "macOS"}),
        encoding="utf-8",
    )
    with (root / "ALL-is-One.app" / "Contents" / "Info.plist").open("wb") as stream:
        plistlib.dump(
            {"CFBundleShortVersionString": "0.1.0", "ALLIsOneBuildIdentity": "wrong"},
            stream,
        )
    (root / "CHECKSUMS.sha256").write_text("", encoding="utf-8")

    assert "Application build identity does not match build metadata." in verifier.verify_distribution(root)


def test_builder_refuses_to_replace_canonical_source_tree() -> None:
    project = Path(__file__).resolve().parents[1]
    builder = _distribution_module(project)
    try:
        builder.build_distribution(project, output_root=project, replace=True)
    except ValueError as error:
        assert "canonical sources" in str(error)
    else:
        raise AssertionError("Distribution build must never replace canonical sources.")
