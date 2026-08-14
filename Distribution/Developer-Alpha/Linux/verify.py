"""Verify a Linux Developer Alpha staging package without executing it."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
from pathlib import Path, PurePosixPath


CHECKSUM_FILE = "CHECKSUMS.sha256"
SCHEMA = "all_is_one_developer_alpha_build.v1"
_SECRET_PATTERNS = (
    re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(rb"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(rb"\bghp_[A-Za-z0-9]{20,}\b"),
    re.compile(rb"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
)
_FORBIDDEN_PARTS = {
    ".git", ".venv", "node_modules", "__pycache__", ".pytest_cache",
    ".mypy_cache", ".env", "runtime-state.json", "resident-runtime.log",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def verify_distribution(root: Path) -> tuple[str, ...]:
    root = root.expanduser().resolve()
    required = (
        "VERSION",
        "release-manifest.json",
        "build-metadata.json",
        CHECKSUM_FILE,
        "launcher.py",
        "install.py",
        "verify.py",
        "share/applications/org.allisone.DeveloperAlpha.desktop",
        "share/icons/hicolor/256x256/apps/org.allisone.DeveloperAlpha.png",
        "runtime/ALL-is-One/main.py",
        "runtime/ALL-is-One/Development/Alpha/linux_resident.py",
        "runtime/ALL-is-One/Development/Alpha/runtime_stack.py",
        "runtime/Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md",
        "runtime/integrity_manifest.json",
    )
    errors = [f"Missing required package path: {name}" for name in required if not (root / name).is_file()]
    if errors:
        return tuple(errors)
    try:
        version = (root / "VERSION").read_text(encoding="utf-8").strip()
        manifest = json.loads((root / "release-manifest.json").read_text(encoding="utf-8"))
        metadata = json.loads((root / "build-metadata.json").read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return (f"Package metadata is unreadable: {type(error).__name__}",)
    if manifest.get("schema") != "all_is_one_developer_alpha_release.v1":
        errors.append("Unsupported release manifest schema.")
    if manifest.get("platform") != "Linux":
        errors.append("Release manifest platform is not Linux.")
    if manifest.get("version") != version:
        errors.append("VERSION and release manifest disagree.")
    if metadata.get("schema") != SCHEMA:
        errors.append("Unsupported build metadata schema.")
    if metadata.get("version") != version:
        errors.append("VERSION and build metadata disagree.")
    revision = metadata.get("source_revision")
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        errors.append("Build metadata requires an exact lowercase Git source revision.")
    if metadata.get("reproducible") is not True or metadata.get("platform") != "Linux":
        errors.append("Build metadata does not declare reproducible Linux staging.")
    if (
        metadata.get("runtime_assets_bundled") is not False
        or metadata.get("runtime_ready") is not False
        or metadata.get("runtime_reason") != "external_runtime_prerequisites_required"
    ):
        errors.append("Source staging must report external runtime prerequisites truthfully.")
    integrity = root / "runtime" / "integrity_manifest.json"
    if metadata.get("integrity_manifest_sha256") != sha256_file(integrity):
        errors.append("Build metadata does not match the bundled integrity manifest.")

    checksums, checksum_errors = _read_checksums(root / CHECKSUM_FILE)
    errors.extend(checksum_errors)
    actual_files = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and path.name != CHECKSUM_FILE
    }
    if set(checksums) != actual_files:
        for missing in sorted(set(checksums) - actual_files):
            errors.append(f"Checksum target is missing: {missing}")
        for extra in sorted(actual_files - set(checksums)):
            errors.append(f"Unlisted package file: {extra}")
    for relative, expected in checksums.items():
        candidate = root / relative
        try:
            if candidate.is_symlink() or not candidate.is_file():
                errors.append(f"Package entry is not a regular file: {relative}")
            elif sha256_file(candidate) != expected:
                errors.append(f"Checksum mismatch: {relative}")
        except OSError:
            errors.append(f"Package entry is unreadable: {relative}")
    for relative in sorted(actual_files):
        parts = PurePosixPath(relative).parts
        if _FORBIDDEN_PARTS.intersection(parts) or relative.endswith((".pyc", ".log")):
            errors.append(f"Forbidden package path: {relative}")
            continue
        candidate = root / relative
        if _contains_secret(candidate):
            errors.append(f"Secret-like content detected: {relative}")
    launcher_mode = stat.S_IMODE((root / "launcher.py").stat().st_mode)
    if launcher_mode != 0o755:
        errors.append("Launcher mode must be 0755.")
    desktop = (root / "share/applications/org.allisone.DeveloperAlpha.desktop").read_text(encoding="utf-8")
    if "Exec=all-is-one-alpha run" not in desktop or "Terminal=false" not in desktop:
        errors.append("Desktop launcher contract is invalid.")
    if "/home/" in desktop or "sudo" in desktop.casefold():
        errors.append("Desktop launcher contains a machine-specific or privileged path.")
    return tuple(errors)


def _read_checksums(path: Path) -> tuple[dict[str, str], tuple[str, ...]]:
    entries: dict[str, str] = {}
    errors: list[str] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        return {}, ("Checksum manifest is unreadable.",)
    for line in lines:
        try:
            digest, relative = line.split("  ", 1)
        except ValueError:
            errors.append("Malformed checksum entry.")
            continue
        pure = PurePosixPath(relative)
        if (
            not re.fullmatch(r"[0-9a-f]{64}", digest)
            or pure.is_absolute()
            or ".." in pure.parts
            or relative in entries
        ):
            errors.append(f"Invalid checksum entry: {relative}")
            continue
        entries[relative] = digest
    return entries, tuple(errors)


def _contains_secret(path: Path) -> bool:
    try:
        if path.stat().st_size > 32 * 1024 * 1024:
            return False
        content = path.read_bytes()
    except OSError:
        return False
    return any(pattern.search(content) for pattern in _SECRET_PATTERNS)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a Linux Developer Alpha package.")
    parser.add_argument("root", type=Path, nargs="?", default=Path(__file__).resolve().parent)
    errors = verify_distribution(parser.parse_args().root)
    if errors:
        print("\n".join(errors))
        return 1
    print("ALL-is-One Linux Developer Alpha distribution: verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
