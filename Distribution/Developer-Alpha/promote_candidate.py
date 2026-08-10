"""Preview or record the personal acceptance of one Developer Alpha candidate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
APPLICATION_ROOT = PROJECT_ROOT / "ALL-is-One"
sys.path.insert(0, str(APPLICATION_ROOT))

from Development.Alpha.release_channels import (  # noqa: E402
    AlphaReleaseChannel,
    AlphaReleaseChannelRegistry,
)


def prepare_candidate_promotion(
    state_file: Path,
    *,
    build_identity: str,
    apply: bool = False,
    personally_accepted: bool = False,
) -> dict[str, Any]:
    state_file = state_file.expanduser().resolve()
    registry = AlphaReleaseChannelRegistry(state_file)
    candidate = registry.get(AlphaReleaseChannel.ALPHA_CANDIDATE)
    if candidate is None or candidate.build_identity != build_identity:
        return {
            "schema": "developer_alpha_candidate_promotion.v1",
            "status": "blocked",
            "applied": False,
            "reason": "requested_build_is_not_current_candidate",
            "personal_acceptance_required": True,
        }
    current = registry.get(AlphaReleaseChannel.ALPHA_CURRENT)
    proposal = {
        "candidate": candidate.to_dict(),
        "target_channel": AlphaReleaseChannel.ALPHA_CURRENT.value,
        "previous_current_to": (
            AlphaReleaseChannel.LAST_KNOWN_GOOD.value if current is not None else None
        ),
        "previous_current": current.to_dict() if current is not None else None,
    }
    if not apply:
        return {
            "schema": "developer_alpha_candidate_promotion.v1",
            "status": "preview",
            "applied": False,
            "personal_acceptance_required": True,
            "proposal": proposal,
        }
    if not personally_accepted:
        return {
            "schema": "developer_alpha_candidate_promotion.v1",
            "status": "blocked",
            "applied": False,
            "reason": "personal_acceptance_missing",
            "personal_acceptance_required": True,
            "proposal": proposal,
        }
    accepted = registry.accept_candidate(
        build_identity=build_identity,
        personally_accepted=True,
    )
    rollback = registry.rollback_reference()
    return {
        "schema": "developer_alpha_candidate_promotion.v1",
        "status": "promoted",
        "applied": True,
        "personal_acceptance_required": True,
        "alpha_current": accepted.to_dict(),
        "last_known_good": rollback.to_dict() if rollback is not None else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-identity", required=True)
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
        help="Write channel metadata. Without this flag the command is read-only.",
    )
    parser.add_argument(
        "--personally-accepted",
        action="store_true",
        help="Record explicit personal acceptance; required together with --apply.",
    )
    arguments = parser.parse_args()
    report = prepare_candidate_promotion(
        arguments.state_file,
        build_identity=arguments.build_identity,
        apply=arguments.apply,
        personally_accepted=arguments.personally_accepted,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] != "blocked" else 1


if __name__ == "__main__":
    raise SystemExit(main())
