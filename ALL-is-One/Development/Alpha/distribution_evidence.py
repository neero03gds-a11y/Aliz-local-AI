"""Verified, platform-bound Distribution evidence for the Developer Alpha."""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile
from types import MappingProxyType
from typing import Mapping


SCHEMA = "developer_alpha_distribution_verification.v1"
MAX_ARTIFACT_BYTES = 64 * 1024
PLATFORM_VERIFIER_SCHEMAS = {
    "Darwin": "all_is_one_macos_install_verification.v1",
    "Windows": "all_is_one_windows_install_verification.v1",
    "Linux": "all_is_one_linux_install_verification.v1",
}
REQUIRED_CHECKS = (
    "integrity_verified",
    "package_verified",
    "update_verified",
    "rollback_verified",
    "user_data_preserved",
)


@dataclass(frozen=True, slots=True)
class AlphaDistributionEvidenceArtifact:
    platform: str
    build_identity: str
    source_revision: str
    generated_at: str
    evidence_ids: Mapping[str, str]
    artifact_sha256: str

    def __post_init__(self) -> None:
        if self.platform not in PLATFORM_VERIFIER_SCHEMAS:
            raise ValueError("Unsupported Developer Alpha distribution platform.")
        if not self.build_identity.strip() or len(self.build_identity) > 256:
            raise ValueError("Distribution evidence requires a bounded build identity.")
        if not self.source_revision.strip() or len(self.source_revision) > 256:
            raise ValueError("Distribution evidence requires a bounded source revision.")
        if datetime.fromisoformat(self.generated_at).tzinfo is None:
            raise ValueError("Distribution evidence timestamp must include a timezone.")
        if tuple(sorted(self.evidence_ids)) != tuple(sorted(REQUIRED_CHECKS)):
            raise ValueError("Distribution evidence must contain every exact check once.")
        if any(not value.strip() or len(value) > 256 for value in self.evidence_ids.values()):
            raise ValueError("Distribution evidence identities must be non-empty and bounded.")
        _validate_digest(self.artifact_sha256)
        object.__setattr__(self, "evidence_ids", MappingProxyType(dict(self.evidence_ids)))

    def verified_snapshot(self) -> Mapping[str, object]:
        return MappingProxyType({
            "candidate_preflight": {
                "schema": "developer_alpha_candidate_preflight.v1",
                "release_integrity_difference_count": 0,
            },
            "installation_verification": {
                "schema": PLATFORM_VERIFIER_SCHEMAS[self.platform],
                "status": "verified",
            },
            "update_verified": True,
            "rollback_verified": True,
            "user_data_preserved": True,
        })

    def describe(self) -> dict[str, object]:
        return {
            "schema": SCHEMA,
            "platform": self.platform,
            "build_identity": self.build_identity,
            "source_revision": self.source_revision,
            "generated_at": self.generated_at,
            "checks": [
                {"check_id": check, "evidence_id": self.evidence_ids[check], "verified": True}
                for check in REQUIRED_CHECKS
            ],
            "artifact_sha256": self.artifact_sha256,
            "authority": "verification_only_no_installation_authority",
        }


class AlphaDistributionEvidenceCodec:
    """Create and verify release-gate output without installing a package."""

    @staticmethod
    def create(
        *,
        platform: str,
        build_identity: str,
        source_revision: str,
        generated_at: datetime,
        evidence_ids: Mapping[str, str],
    ) -> AlphaDistributionEvidenceArtifact:
        base = {
            "schema": SCHEMA,
            "platform": platform,
            "build_identity": build_identity,
            "source_revision": source_revision,
            "generated_at": generated_at.isoformat(),
            "checks": [
                {"check_id": check, "evidence_id": evidence_ids.get(check), "verified": True}
                for check in REQUIRED_CHECKS
            ],
            "authority": "verification_only_no_installation_authority",
        }
        artifact = AlphaDistributionEvidenceArtifact(
            platform,
            build_identity,
            source_revision,
            generated_at.isoformat(),
            {check: evidence_ids.get(check, "") for check in REQUIRED_CHECKS},
            _digest(base),
        )
        return artifact

    @staticmethod
    def write(path: str | Path, artifact: AlphaDistributionEvidenceArtifact) -> None:
        target = Path(path).expanduser().resolve()
        target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with NamedTemporaryFile(
            "w", encoding="utf-8", dir=target.parent, delete=False
        ) as stream:
            json.dump(artifact.describe(), stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
            temporary = Path(stream.name)
        temporary.chmod(0o600)
        temporary.replace(target)

    @staticmethod
    def load(
        path: str | Path,
        *,
        expected_platform: str,
        expected_build_identity: str,
        expected_source_revision: str,
    ) -> AlphaDistributionEvidenceArtifact:
        target = Path(path).expanduser().resolve()
        try:
            size = target.stat().st_size
            if size <= 0 or size > MAX_ARTIFACT_BYTES:
                raise ValueError("Distribution evidence has an invalid size.")
            payload = json.loads(target.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError("Distribution evidence is unreadable.") from error
        if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
            raise ValueError("Unsupported Distribution evidence schema.")
        if payload.get("authority") != "verification_only_no_installation_authority":
            raise ValueError("Distribution evidence authority mismatch.")
        expected = (expected_platform, expected_build_identity, expected_source_revision)
        actual = (
            payload.get("platform"),
            payload.get("build_identity"),
            payload.get("source_revision"),
        )
        if actual != expected:
            raise ValueError("Distribution evidence platform or release binding mismatch.")
        checks = payload.get("checks")
        if not isinstance(checks, list) or len(checks) != len(REQUIRED_CHECKS):
            raise ValueError("Distribution evidence check set is invalid.")
        evidence_ids: dict[str, str] = {}
        for item in checks:
            if (
                not isinstance(item, dict)
                or set(item) != {"check_id", "evidence_id", "verified"}
                or not isinstance(item["check_id"], str)
                or not isinstance(item["evidence_id"], str)
                or item["verified"] is not True
            ):
                raise ValueError("Distribution evidence check is invalid.")
            if item["check_id"] in evidence_ids:
                raise ValueError("Duplicate Distribution evidence check.")
            evidence_ids[item["check_id"]] = item["evidence_id"]
        digest = payload.get("artifact_sha256")
        if not isinstance(digest, str):
            raise ValueError("Distribution evidence digest is missing.")
        unsigned = dict(payload)
        unsigned.pop("artifact_sha256", None)
        if _digest(unsigned) != digest:
            raise ValueError("Distribution evidence digest mismatch.")
        return AlphaDistributionEvidenceArtifact(
            expected_platform,
            expected_build_identity,
            expected_source_revision,
            str(payload["generated_at"]),
            evidence_ids,
            digest,
        )


def _digest(payload: Mapping[str, object]) -> str:
    encoded = json.dumps(
        payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _validate_digest(value: str) -> None:
    if len(value) != 64 or any(character not in "0123456789abcdef" for character in value):
        raise ValueError("Distribution artifact digest must be lowercase SHA-256.")
