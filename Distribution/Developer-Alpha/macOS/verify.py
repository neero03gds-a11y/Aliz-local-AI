"""Verify one built Developer Alpha distribution without executing it."""

from __future__ import annotations

import argparse
import hashlib
import json
import plistlib
from pathlib import Path


def verify_distribution(root: Path) -> tuple[str, ...]:
    root = root.expanduser().resolve()
    required = (
        root / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One",
        root / "ALL-is-One.app" / "Contents" / "Info.plist",
        root / "ALL-is-One.app" / "Contents" / "Resources" / "integrity_manifest.json",
        root / "ALL-is-One.app" / "Contents" / "Resources" / "build-metadata.json",
        root / "release-manifest.json",
        root / "build-metadata.json",
        root / "CHECKSUMS.sha256",
    )
    errors = [f"Missing required package path: {path.relative_to(root)}" for path in required if not path.is_file()]
    manifest_path = root / "release-manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("schema") != "all_is_one_developer_alpha_release.v1":
            errors.append("Unsupported release manifest schema.")
        if manifest.get("platform") != "macOS":
            errors.append("Release manifest platform is not macOS.")
    metadata_path = root / "build-metadata.json"
    plist_path = root / "ALL-is-One.app" / "Contents" / "Info.plist"
    integrity_path = root / "ALL-is-One.app" / "Contents" / "Resources" / "integrity_manifest.json"
    if metadata_path.is_file():
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if metadata.get("schema") != "all_is_one_developer_alpha_build.v1":
            errors.append("Unsupported build metadata schema.")
        if integrity_path.is_file():
            digest = hashlib.sha256(integrity_path.read_bytes()).hexdigest()
            if metadata.get("integrity_manifest_sha256") != digest:
                errors.append("Build metadata does not match the bundled integrity manifest.")
        if plist_path.is_file():
            try:
                with plist_path.open("rb") as stream:
                    plist = plistlib.load(stream)
            except (OSError, plistlib.InvalidFileException):
                errors.append("Application Info.plist is invalid.")
            else:
                if plist.get("ALLIsOneBuildIdentity") != metadata.get("build_identity"):
                    errors.append("Application build identity does not match build metadata.")
                if plist.get("CFBundleShortVersionString") != metadata.get("version"):
                    errors.append("Application version does not match build metadata.")
    checksum_path = root / "CHECKSUMS.sha256"
    if checksum_path.is_file():
        for line in checksum_path.read_text(encoding="utf-8").splitlines():
            try:
                digest, relative = line.split("  ", 1)
            except ValueError:
                errors.append("Malformed checksum entry.")
                continue
            candidate = root / relative
            if not candidate.is_file():
                errors.append(f"Checksum target is missing: {relative}")
            elif hashlib.sha256(candidate.read_bytes()).hexdigest() != digest:
                errors.append(f"Checksum mismatch: {relative}")
    return tuple(errors)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a macOS Developer Alpha distribution.")
    parser.add_argument("root", type=Path, nargs="?", default=Path(__file__).resolve().parent)
    errors = verify_distribution(parser.parse_args().root)
    if errors:
        print("\n".join(errors))
        return 1
    print("ALL-is-One Developer Alpha distribution: verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
