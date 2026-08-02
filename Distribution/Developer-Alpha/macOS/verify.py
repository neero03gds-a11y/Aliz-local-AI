"""Verify one built Developer Alpha distribution without executing it."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def verify_distribution(root: Path) -> tuple[str, ...]:
    root = root.expanduser().resolve()
    required = (
        root / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One",
        root / "ALL-is-One.app" / "Contents" / "Info.plist",
        root / "ALL-is-One.app" / "Contents" / "Resources" / "integrity_manifest.json",
        root / "release-manifest.json",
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
