"""Read-only preflight for an icon-launched personal Developer Alpha test."""

from __future__ import annotations

import argparse
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[2]
APPLICATION_ROOT = PROJECT_ROOT / "ALL-is-One"
sys.path.insert(0, str(APPLICATION_ROOT))

from Core.release_integrity import compare_release_manifest  # noqa: E402
from Development.Alpha.runtime_readiness import AlphaRuntimeReadinessAuditor  # noqa: E402


def _distribution_verifier():
    path = Path(__file__).resolve().parent / "macOS" / "verify.py"
    spec = spec_from_file_location("all_is_one_alpha_distribution_verifier", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Developer Alpha distribution verifier is unavailable.")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def candidate_preflight(
    project_root: Path,
    distribution: Path,
    *,
    system_name: str | None = None,
) -> dict[str, object]:
    project_root = project_root.expanduser().resolve()
    distribution = distribution.expanduser().resolve()
    readiness = AlphaRuntimeReadinessAuditor(
        project_root / "ALL-is-One", system_name=system_name
    ).inspect()
    integrity_differences = compare_release_manifest(project_root)
    required_distribution_files = (
        distribution / "ALL-is-One.app" / "Contents" / "MacOS" / "ALL-is-One",
        distribution / "release-manifest.json",
        distribution / "build-metadata.json",
        distribution / "CHECKSUMS.sha256",
        distribution / "install.sh",
        distribution / "uninstall.sh",
    )
    missing = tuple(
        path.relative_to(distribution).as_posix()
        for path in required_distribution_files
        if not path.is_file()
    )
    distribution_errors = (
        tuple(_distribution_verifier().verify_distribution(distribution))
        if distribution.is_dir()
        else ("Developer Alpha distribution directory is missing.",)
    )
    build_identity = None
    metadata_path = distribution / "build-metadata.json"
    if metadata_path.is_file():
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            value = metadata.get("build_identity")
            build_identity = value if isinstance(value, str) and value.strip() else None
        except (OSError, json.JSONDecodeError):
            pass
    preflight_ready = (
        readiness.runtime_ready
        and not integrity_differences
        and not missing
        and not distribution_errors
        and build_identity is not None
    )
    return {
        "schema": "developer_alpha_candidate_preflight.v1",
        "preflight_ready": preflight_ready,
        "personal_acceptance_required": True,
        "runtime_readiness": readiness.to_dict(),
        "release_integrity_difference_count": len(integrity_differences),
        "distribution_missing": missing,
        "distribution_errors": distribution_errors,
        "build_identity": build_identity,
        "next_step": (
            "Run verify.sh, install with explicit approval, then execute the personal smoke checklist."
            if preflight_ready
            else "Resolve blocked or missing preflight items before installation."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument(
        "--distribution",
        type=Path,
        default=PROJECT_ROOT / "dist" / "Developer-Alpha" / "macOS",
    )
    arguments = parser.parse_args()
    report = candidate_preflight(arguments.project_root, arguments.distribution)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["preflight_ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
