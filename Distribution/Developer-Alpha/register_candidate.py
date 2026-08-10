"""Prepare or explicitly register one verified Developer Alpha candidate."""

from __future__ import annotations

import argparse
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
APPLICATION_ROOT = PROJECT_ROOT / "ALL-is-One"
sys.path.insert(0, str(APPLICATION_ROOT))

from Development.Alpha.release_channels import AlphaReleaseChannelRegistry  # noqa: E402


def _preflight_module():
    path = Path(__file__).resolve().parent / "verify_candidate.py"
    spec = spec_from_file_location("all_is_one_alpha_candidate_preflight", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Developer Alpha candidate preflight is unavailable.")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prepare_candidate_registration(
    project_root: Path,
    distribution: Path,
    state_file: Path,
    *,
    apply: bool = False,
    system_name: str | None = None,
) -> dict[str, Any]:
    project_root = project_root.expanduser().resolve()
    distribution = distribution.expanduser().resolve()
    state_file = state_file.expanduser().resolve()
    preflight = _preflight_module().candidate_preflight(
        project_root, distribution, system_name=system_name
    )
    if preflight.get("preflight_ready") is not True:
        return {
            "schema": "developer_alpha_candidate_registration.v1",
            "status": "blocked",
            "applied": False,
            "personal_acceptance_required": True,
            "preflight": preflight,
        }
    metadata = _read_build_metadata(distribution / "build-metadata.json")
    digest = metadata.get("integrity_manifest_sha256")
    if not isinstance(digest, str):
        raise ValueError("Developer Alpha build metadata has no integrity digest.")
    proposal = {
        "build_identity": preflight["build_identity"],
        "distribution_path": str(distribution),
        "integrity_manifest_sha256": digest,
        "target_channel": "alpha-candidate",
    }
    if not apply:
        return {
            "schema": "developer_alpha_candidate_registration.v1",
            "status": "preview",
            "applied": False,
            "personal_acceptance_required": True,
            "proposal": proposal,
            "state_file": str(state_file),
        }
    registry = AlphaReleaseChannelRegistry(state_file)
    reference = registry.register_verified_candidate(
        distribution_path=distribution,
        preflight_report=preflight,
        integrity_manifest_sha256=digest,
    )
    return {
        "schema": "developer_alpha_candidate_registration.v1",
        "status": "registered",
        "applied": True,
        "personal_acceptance_required": True,
        "candidate": reference.to_dict(),
        "state_file": str(state_file),
    }


def _read_build_metadata(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError("Developer Alpha build metadata is unreadable.") from error
    if payload.get("schema") != "all_is_one_developer_alpha_build.v1":
        raise ValueError("Unsupported Developer Alpha build metadata.")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument(
        "--distribution",
        type=Path,
        default=PROJECT_ROOT / "dist" / "Developer-Alpha" / "macOS",
    )
    parser.add_argument(
        "--state-file",
        type=Path,
        default=Path.home()
        / "Library"
        / "Application Support"
        / "ALL-is-One"
        / "releases"
        / "channels.json",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Persist the verified candidate. Without this flag the command is read-only.",
    )
    arguments = parser.parse_args()
    report = prepare_candidate_registration(
        arguments.project_root,
        arguments.distribution,
        arguments.state_file,
        apply=arguments.apply,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] != "blocked" else 1


if __name__ == "__main__":
    raise SystemExit(main())
