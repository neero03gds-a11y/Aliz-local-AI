"""Explicitly check or generate the Developer Alpha integrity release artifact."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "ALL-is-One"))

from Core.integrity import IntegrityService  # noqa: E402
from Core.release_integrity import compare_release_manifest  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--write", action="store_true", help="Deliberately replace the release artifact.")
    arguments = parser.parse_args()
    root = arguments.project_root.expanduser().resolve()
    if arguments.write:
        manifest = IntegrityService(root).write_local_manifest()
        print(f"Wrote {len(manifest.entries)} managed entries to {root / 'integrity_manifest.json'}")
        return 0
    differences = compare_release_manifest(root)
    if differences:
        print("Release integrity manifest is stale:", file=sys.stderr)
        for difference in differences:
            print(f"- {difference.path}: {difference.reason}", file=sys.stderr)
        return 1
    print("Release integrity manifest matches canonical managed sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
