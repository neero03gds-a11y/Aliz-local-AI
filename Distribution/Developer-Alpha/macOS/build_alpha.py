"""Build the canonical source-linked macOS Developer Alpha package."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parents[2]
APPLICATION_ROOT = PROJECT_ROOT / "ALL-is-One"
sys.path.insert(0, str(APPLICATION_ROOT))

from Installer.macOS.build_developer_alpha import build_bundle  # noqa: E402
from Core.release_integrity import assert_release_manifest_current  # noqa: E402
from Development.Alpha.lifecycle_evidence import AlphaLifecycleEvidenceCodec  # noqa: E402


def build_distribution(
    project_root: Path = PROJECT_ROOT,
    *,
    output_root: Path | None = None,
    replace: bool = False,
    source_revision: str | None = None,
    lifecycle_evidence: Path | None = None,
) -> Path:
    project_root = project_root.expanduser().resolve()
    recipe = project_root / "Distribution" / "Developer-Alpha" / "macOS"
    destination = (output_root or project_root / "dist" / "Developer-Alpha" / "macOS").resolve()
    application_root = project_root / "ALL-is-One"
    if (
        destination == project_root
        or recipe.is_relative_to(destination)
        or application_root.is_relative_to(destination)
    ):
        raise ValueError("The distribution output cannot contain or replace canonical sources.")
    manifest = json.loads((recipe / "release-manifest.json").read_text(encoding="utf-8"))
    version = (recipe / "VERSION").read_text(encoding="utf-8").strip()
    if manifest.get("version") != version:
        raise ValueError("VERSION and release-manifest.json disagree.")
    assert_release_manifest_current(project_root)
    if destination.exists() and not replace:
        raise FileExistsError("The Developer Alpha distribution exists; use explicit --replace.")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    integrity_path = project_root / "integrity_manifest.json"
    integrity_digest = hashlib.sha256(integrity_path.read_bytes()).hexdigest()
    build_identity = f"{version}+integrity.{integrity_digest[:16]}"
    revision = (source_revision or "").strip()
    if lifecycle_evidence is not None:
        if not revision:
            raise ValueError("Lifecycle evidence requires an exact source revision.")
        AlphaLifecycleEvidenceCodec.load(
            lifecycle_evidence,
            expected_build_identity=build_identity,
            expected_source_revision=revision,
        )
    build_metadata = {
        "schema": "all_is_one_developer_alpha_build.v1",
        "version": version,
        "build_identity": build_identity,
        "integrity_manifest_sha256": integrity_digest,
        "source_linked": True,
        "source_revision": revision or None,
        "lifecycle_evidence_included": lifecycle_evidence is not None,
    }
    bundle = build_bundle(
        project_root,
        destination,
        version=version,
        build_identity=build_identity,
        source_revision=revision or None,
        lifecycle_evidence=lifecycle_evidence,
    )
    resources = bundle / "Contents" / "Resources"
    shutil.copy2(recipe / "release-manifest.json", resources / "release-manifest.json")
    shutil.copy2(integrity_path, resources / "integrity_manifest.json")
    metadata_text = json.dumps(build_metadata, ensure_ascii=False, indent=2) + "\n"
    (resources / "build-metadata.json").write_text(metadata_text, encoding="utf-8")
    (destination / "build-metadata.json").write_text(metadata_text, encoding="utf-8")
    for name in ("release-manifest.json", "INSTALLATION.md", "verify.py", "verify.sh", "install.py", "install.sh", "uninstall.sh"):
        shutil.copy2(recipe / name, destination / name)
    _write_checksums(destination)
    return destination


def _write_checksums(distribution: Path) -> None:
    checksum_file = distribution / "CHECKSUMS.sha256"
    paths = sorted(
        path for path in distribution.rglob("*")
        if path.is_file() and path != checksum_file
    )
    lines = [
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(distribution).as_posix()}"
        for path in paths
    ]
    checksum_file.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the macOS Developer Alpha distribution.")
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--replace", action="store_true")
    parser.add_argument("--source-revision")
    parser.add_argument("--lifecycle-evidence", type=Path)
    arguments = parser.parse_args()
    print(build_distribution(
        arguments.project_root,
        output_root=arguments.output_root,
        replace=arguments.replace,
        source_revision=arguments.source_revision,
        lifecycle_evidence=arguments.lifecycle_evidence,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
