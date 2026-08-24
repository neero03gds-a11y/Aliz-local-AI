"""Build a deterministic Linux Developer Alpha staging directory."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from typing import Iterable


HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parents[2]
APPLICATION_ROOT = PROJECT_ROOT / "ALL-is-One"
sys.path.insert(0, str(APPLICATION_ROOT))

from Core.release_integrity import assert_release_manifest_current  # noqa: E402


_SOURCE_PREFIXES = ("ALL-is-One/", "Docs/Constitution/")
_SOURCE_FILES = {"integrity_manifest.json", "requirements.txt"}
_EXCLUDED_PARTS = {
    ".git", ".venv", "node_modules", "__pycache__", ".pytest_cache",
    ".mypy_cache", ".next", "dist", "build",
}
_RECIPE_FILES = (
    "VERSION", "release-manifest.json", "INSTALLATION.md", "launcher.py",
    "install.py", "verify.py",
)


def build_distribution(
    project_root: Path = PROJECT_ROOT,
    *,
    output_root: Path | None = None,
    replace: bool = False,
    source_revision: str | None = None,
    tracked_files: Iterable[str] | None = None,
) -> Path:
    project_root = project_root.expanduser().resolve()
    recipe = project_root / "Distribution" / "Developer-Alpha" / "Linux"
    destination = (
        output_root or project_root / "dist" / "Developer-Alpha" / "Linux"
    ).expanduser().resolve()
    _validate_destination(project_root, recipe, destination)
    version = (recipe / "VERSION").read_text(encoding="utf-8").strip()
    manifest = json.loads((recipe / "release-manifest.json").read_text(encoding="utf-8"))
    if manifest.get("version") != version or manifest.get("platform") != "Linux":
        raise ValueError("Linux VERSION and release-manifest.json disagree.")
    if tracked_files is None:
        head_revision = _git_revision(project_root)
        if source_revision is not None and source_revision != head_revision:
            raise ValueError("Requested source revision does not match canonical Git HEAD.")
        revision = head_revision
    else:
        revision = source_revision or _git_revision(project_root)
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Linux staging requires an exact lowercase Git source revision.")
    assert_release_manifest_current(project_root)
    inventory = tuple(sorted(set(tracked_files or _git_tracked_files(project_root))))
    selected = tuple(relative for relative in inventory if _include_source(relative))
    if "ALL-is-One/main.py" not in selected:
        raise ValueError("Canonical source inventory does not contain main.py.")
    integrity_path = project_root / "integrity_manifest.json"
    integrity_digest = _sha256_file(integrity_path)
    build_identity = (
        f"{version}+git.{revision[:12]}+integrity.{integrity_digest[:12]}"
    )
    metadata = {
        "schema": "all_is_one_developer_alpha_build.v1",
        "version": version,
        "platform": "Linux",
        "build_identity": build_identity,
        "source_revision": revision,
        "integrity_manifest_sha256": integrity_digest,
        "source_file_count": len(selected),
        "reproducible": True,
        "runtime_assets_bundled": False,
        "runtime_ready": False,
        "runtime_reason": "external_runtime_prerequisites_required",
        "user_data_bundled": False,
        "secrets_bundled": False,
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{destination.name}.build-", dir=destination.parent))
    try:
        for relative in selected:
            source = project_root / relative
            target = temporary / "runtime" / relative
            _copy_regular(source, target, 0o644)
        for name in _RECIPE_FILES:
            _copy_regular(recipe / name, temporary / name, 0o755 if name == "launcher.py" else 0o644)
        _copy_regular(
            recipe / "org.allisone.DeveloperAlpha.desktop.in",
            temporary / "share/applications/org.allisone.DeveloperAlpha.desktop",
            0o644,
        )
        _copy_regular(
            project_root / "ALL-is-One/Presentation/Dashboard/public/all-is-one-icon.png",
            temporary / "share/icons/hicolor/256x256/apps/org.allisone.DeveloperAlpha.png",
            0o644,
        )
        (temporary / "build-metadata.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        (temporary / "build-metadata.json").chmod(0o644)
        _write_checksums(temporary)
        verification_errors = _verify_staged(temporary)
        if verification_errors:
            raise ValueError(
                "Built Linux staging package failed verification: "
                + "; ".join(verification_errors[:8])
            )
        if destination.exists():
            if not replace:
                raise FileExistsError("Linux Developer Alpha staging exists; use explicit --replace.")
            _assert_replaceable(destination)
            shutil.rmtree(destination)
        os.replace(temporary, destination)
    except Exception:
        if temporary.exists():
            shutil.rmtree(temporary)
        raise
    return destination


def _validate_destination(project_root: Path, recipe: Path, destination: Path) -> None:
    application = project_root / "ALL-is-One"
    if (
        destination == project_root
        or destination == application
        or recipe.is_relative_to(destination)
        or application.is_relative_to(destination)
    ):
        raise ValueError("Distribution output cannot contain or replace canonical sources.")


def _assert_replaceable(destination: Path) -> None:
    metadata_path = destination / "build-metadata.json"
    try:
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError("Refusing to replace an unverified output directory.") from error
    if metadata.get("schema") != "all_is_one_developer_alpha_build.v1" or metadata.get("platform") != "Linux":
        raise ValueError("Refusing to replace a non-Linux-Alpha output directory.")


def _git_revision(project_root: Path) -> str:
    completed = subprocess.run(
        ("git", "-C", str(project_root), "rev-parse", "HEAD"),
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


def _git_tracked_files(project_root: Path) -> tuple[str, ...]:
    completed = subprocess.run(
        ("git", "-C", str(project_root), "ls-files", "-z"),
        check=True,
        capture_output=True,
    )
    return tuple(
        item.decode("utf-8")
        for item in completed.stdout.split(b"\0")
        if item
    )


def _include_source(relative: str) -> bool:
    pure = PurePosixPath(relative)
    if pure.is_absolute() or ".." in pure.parts or _EXCLUDED_PARTS.intersection(pure.parts):
        return False
    if relative.startswith("ALL-is-One/test_") or relative.endswith((".pyc", ".log")):
        return False
    if pure.name in {".env", "engine.json", "runtime-state.json"}:
        return False
    return relative in _SOURCE_FILES or relative.startswith(_SOURCE_PREFIXES)


def _copy_regular(source: Path, target: Path, mode: int) -> None:
    if source.is_symlink() or not source.is_file():
        raise ValueError(f"Canonical package source is not a regular file: {source}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    target.chmod(mode)


def _write_checksums(distribution: Path) -> None:
    checksum = distribution / "CHECKSUMS.sha256"
    paths = sorted(
        path for path in distribution.rglob("*")
        if path.is_file() and path != checksum
    )
    checksum.write_text(
        "".join(
            f"{_sha256_file(path)}  {path.relative_to(distribution).as_posix()}\n"
            for path in paths
        ),
        encoding="utf-8",
    )
    checksum.chmod(0o644)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _verify_staged(distribution: Path) -> tuple[str, ...]:
    namespace = runpy.run_path(str(distribution / "verify.py"), run_name="linux_staging_verifier")
    verifier = namespace.get("verify_distribution")
    if not callable(verifier):
        return ("Linux staging verifier could not be loaded.",)
    return tuple(verifier(distribution))


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the Linux Developer Alpha staging package.")
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--source-revision")
    parser.add_argument("--replace", action="store_true")
    arguments = parser.parse_args()
    print(build_distribution(
        arguments.project_root,
        output_root=arguments.output_root,
        replace=arguments.replace,
        source_revision=arguments.source_revision,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
