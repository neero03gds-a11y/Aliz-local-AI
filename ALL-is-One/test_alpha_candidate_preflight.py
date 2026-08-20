import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import plistlib

from Core.integrity import IntegrityService


def _module(project_root: Path):
    path = project_root / "Distribution" / "Developer-Alpha" / "verify_candidate.py"
    spec = spec_from_file_location("alpha_candidate_preflight", path)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_preflight_refuses_missing_distribution(tmp_path: Path) -> None:
    project = Path(__file__).resolve().parents[1]
    report = _module(project).candidate_preflight(project, tmp_path / "missing")
    assert report["preflight_ready"] is False
    assert "ALL-is-One.app/Contents/MacOS/ALL-is-One" in report["distribution_missing"]
    assert report["personal_acceptance_required"] is True


def test_preflight_accepts_complete_fixture_without_waiving_personal_acceptance(tmp_path: Path) -> None:
    project = tmp_path / "project"
    application = project / "ALL-is-One"
    for relative in (
        "Core",
        "Engine",
        "Platform",
        "Skills",
        "Interaction",
        "config",
        "Presentation/Dashboard/app",
        "Presentation/Dashboard/dist/server",
        "Presentation/Dashboard/node_modules/vinext/dist/server",
    ):
        (application / relative).mkdir(parents=True, exist_ok=True)
    (project / "Docs" / "Constitution").mkdir(parents=True)
    for relative, content in (
        ("ALL-is-One/main.py", "pass\n"),
        ("ALL-is-One/config/engine.example.json", "{}\n"),
        ("ALL-is-One/Presentation/Dashboard/package.json", "{}\n"),
        ("ALL-is-One/Presentation/Dashboard/app/page.tsx", "export default null\n"),
        ("ALL-is-One/Presentation/Dashboard/dist/server/index.js", ""),
        ("ALL-is-One/Presentation/Dashboard/node_modules/vinext/dist/server/prod-server.js", ""),
        ("requirements.txt", "\n"),
        ("Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md", "constitution\n"),
    ):
        (project / relative).write_text(content, encoding="utf-8")
    IntegrityService(project).write_local_manifest()
    distribution = project / "dist" / "Developer-Alpha" / "macOS"
    for relative in (
        "ALL-is-One.app/Contents/MacOS/ALL-is-One",
        "install.py",
        "install.sh",
        "uninstall.sh",
    ):
        path = distribution / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
    resources = distribution / "ALL-is-One.app" / "Contents" / "Resources"
    resources.mkdir(parents=True)
    integrity = resources / "integrity_manifest.json"
    integrity.write_text("{}", encoding="utf-8")
    build_identity = "0.1.0+integrity.fixture"
    metadata = {
        "schema": "all_is_one_developer_alpha_build.v1",
        "version": "0.1.0",
        "build_identity": build_identity,
        "integrity_manifest_sha256": hashlib.sha256(integrity.read_bytes()).hexdigest(),
    }
    metadata_text = json.dumps(metadata)
    (distribution / "build-metadata.json").write_text(metadata_text, encoding="utf-8")
    (resources / "build-metadata.json").write_text(metadata_text, encoding="utf-8")
    (distribution / "release-manifest.json").write_text(
        json.dumps({"schema": "all_is_one_developer_alpha_release.v1", "platform": "macOS"}),
        encoding="utf-8",
    )
    with (distribution / "ALL-is-One.app" / "Contents" / "Info.plist").open("wb") as stream:
        plistlib.dump(
            {"CFBundleShortVersionString": "0.1.0", "ALLIsOneBuildIdentity": build_identity},
            stream,
        )
    checksum = distribution / "CHECKSUMS.sha256"
    lines = []
    for path in sorted(item for item in distribution.rglob("*") if item.is_file()):
        relative = path.relative_to(distribution).as_posix()
        lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {relative}")
    checksum.write_text("\n".join(lines) + "\n", encoding="utf-8")
    module = _module(Path(__file__).resolve().parents[1])
    report = module.candidate_preflight(project, distribution, system_name="Darwin")
    assert report["preflight_ready"] is True
    assert report["personal_acceptance_required"] is True
    assert report["build_identity"] == build_identity
    assert report["distribution_errors"] == ()


def test_preflight_rejects_a_tampered_candidate(tmp_path: Path) -> None:
    project = Path(__file__).resolve().parents[1]
    distribution = tmp_path / "candidate"
    executable = distribution / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One"
    executable.parent.mkdir(parents=True)
    executable.write_text("tampered", encoding="utf-8")

    report = _module(project).candidate_preflight(project, distribution)

    assert report["preflight_ready"] is False
    assert report["distribution_errors"]
