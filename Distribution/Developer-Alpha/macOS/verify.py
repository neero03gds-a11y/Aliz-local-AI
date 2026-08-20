"""Verify one built Developer Alpha distribution without executing it."""

from __future__ import annotations

import argparse
import hashlib
import json
import plistlib
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[3]


def verify_distribution(root: Path) -> tuple[str, ...]:
    root = root.expanduser().resolve()
    required = (
        root / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One",
        root / "ALL-is-One.app" / "Contents" / "Info.plist",
        root / "ALL-is-One.app" / "Contents" / "Resources" / "integrity_manifest.json",
        root / "ALL-is-One.app" / "Contents" / "Resources" / "build-metadata.json",
        root / "install.py",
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
    bundled_metadata_path = root / "ALL-is-One.app" / "Contents" / "Resources" / "build-metadata.json"
    plist_path = root / "ALL-is-One.app" / "Contents" / "Info.plist"
    integrity_path = root / "ALL-is-One.app" / "Contents" / "Resources" / "integrity_manifest.json"
    if metadata_path.is_file():
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if bundled_metadata_path.is_file():
            try:
                bundled_metadata = json.loads(bundled_metadata_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                errors.append("Bundled build metadata is invalid.")
            else:
                if bundled_metadata != metadata:
                    errors.append("Bundled and distribution build metadata disagree.")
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
                if plist.get("ALLIsOneSourceRevision") != metadata.get("source_revision"):
                    errors.append("Application source revision does not match build metadata.")
        lifecycle_path = root / "ALL-is-One.app" / "Contents" / "Resources" / "lifecycle-evidence.json"
        if metadata.get("lifecycle_evidence_included") is True:
            if not lifecycle_path.is_file():
                errors.append("Declared lifecycle evidence is missing.")
            else:
                try:
                    _lifecycle_codec(root).load(
                        lifecycle_path,
                        expected_build_identity=str(metadata.get("build_identity", "")),
                        expected_source_revision=str(metadata.get("source_revision", "")),
                    )
                except ValueError as error:
                    errors.append(f"Lifecycle evidence is invalid: {error}")
        elif lifecycle_path.exists():
            errors.append("Undeclared lifecycle evidence is present.")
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


def _lifecycle_codec(root: Path):
    marker = root / "ALL-is-One.app" / "Contents" / "Resources" / "developer-source-root.txt"
    application_root = PROJECT_ROOT / "ALL-is-One"
    try:
        candidate = Path(marker.read_text(encoding="utf-8").strip()).expanduser().resolve()
        if (candidate / "Development" / "Alpha" / "lifecycle_evidence.py").is_file():
            application_root = candidate
    except OSError:
        pass
    if str(application_root) not in sys.path:
        sys.path.insert(0, str(application_root))
    from Development.Alpha.lifecycle_evidence import AlphaLifecycleEvidenceCodec
    return AlphaLifecycleEvidenceCodec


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
