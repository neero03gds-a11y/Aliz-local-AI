"""Verified, build-bound lifecycle evidence for the Developer Alpha."""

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


SCHEMA = "developer_alpha_lifecycle_verification.v1"
MAX_ARTIFACT_BYTES = 64 * 1024
REQUIRED_CHECKS = (
    "graceful_shutdown",
    "explicit_restart",
    "failure_state_published",
    "startup_rollback",
)


@dataclass(frozen=True, slots=True)
class AlphaLifecycleProof:
    check_id: str
    evidence_id: str
    verified: bool

    def __post_init__(self) -> None:
        if self.check_id not in REQUIRED_CHECKS:
            raise ValueError(f"Unsupported Alpha lifecycle check: {self.check_id}")
        if not self.evidence_id.strip() or len(self.evidence_id) > 256:
            raise ValueError("Alpha lifecycle evidence requires a bounded identity.")
        if self.verified is not True:
            raise ValueError("Only independently verified lifecycle evidence is admissible.")

    def describe(self) -> dict[str, object]:
        return {
            "check_id": self.check_id,
            "evidence_id": self.evidence_id,
            "verified": True,
        }


@dataclass(frozen=True, slots=True)
class AlphaLifecycleEvidenceArtifact:
    build_identity: str
    source_revision: str
    generated_at: str
    proofs: Mapping[str, AlphaLifecycleProof]
    artifact_sha256: str

    def __post_init__(self) -> None:
        if not self.build_identity.strip() or len(self.build_identity) > 256:
            raise ValueError("Alpha lifecycle evidence requires a build identity.")
        if not self.source_revision.strip() or len(self.source_revision) > 256:
            raise ValueError("Alpha lifecycle evidence requires a source revision.")
        moment = datetime.fromisoformat(self.generated_at)
        if moment.tzinfo is None:
            raise ValueError("Alpha lifecycle evidence timestamp must include a timezone.")
        if tuple(sorted(self.proofs)) != tuple(sorted(REQUIRED_CHECKS)):
            raise ValueError("Alpha lifecycle evidence must contain every exact check once.")
        if any(key != proof.check_id for key, proof in self.proofs.items()):
            raise ValueError("Alpha lifecycle proof identity mismatch.")
        _validate_digest(self.artifact_sha256)
        object.__setattr__(self, "proofs", MappingProxyType(dict(self.proofs)))

    def verified_snapshot(self) -> Mapping[str, object]:
        """Return only booleans consumed by the journey composer."""
        return MappingProxyType({key: self.proofs[key].verified for key in REQUIRED_CHECKS})

    def describe(self) -> dict[str, object]:
        return {
            "schema": SCHEMA,
            "build_identity": self.build_identity,
            "source_revision": self.source_revision,
            "generated_at": self.generated_at,
            "proofs": [self.proofs[key].describe() for key in REQUIRED_CHECKS],
            "artifact_sha256": self.artifact_sha256,
            "authority": "verification_only_no_runtime_control",
        }


class AlphaLifecycleEvidenceCodec:
    """Create and verify immutable evidence; never execute lifecycle actions."""

    @staticmethod
    def create(
        *,
        build_identity: str,
        source_revision: str,
        generated_at: datetime,
        evidence_ids: Mapping[str, str],
    ) -> AlphaLifecycleEvidenceArtifact:
        proofs = {
            check: AlphaLifecycleProof(check, evidence_ids.get(check, ""), True)
            for check in REQUIRED_CHECKS
        }
        base = {
            "schema": SCHEMA,
            "build_identity": build_identity,
            "source_revision": source_revision,
            "generated_at": generated_at.isoformat(),
            "proofs": [proofs[key].describe() for key in REQUIRED_CHECKS],
            "authority": "verification_only_no_runtime_control",
        }
        digest = _digest(base)
        return AlphaLifecycleEvidenceArtifact(
            build_identity,
            source_revision,
            generated_at.isoformat(),
            proofs,
            digest,
        )

    @staticmethod
    def write(path: str | Path, artifact: AlphaLifecycleEvidenceArtifact) -> None:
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
        expected_build_identity: str,
        expected_source_revision: str,
    ) -> AlphaLifecycleEvidenceArtifact:
        target = Path(path).expanduser().resolve()
        try:
            size = target.stat().st_size
            if size <= 0 or size > MAX_ARTIFACT_BYTES:
                raise ValueError("Alpha lifecycle evidence has an invalid size.")
            payload = json.loads(target.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError("Alpha lifecycle evidence is unreadable.") from error
        if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
            raise ValueError("Unsupported Alpha lifecycle evidence schema.")
        if payload.get("authority") != "verification_only_no_runtime_control":
            raise ValueError("Alpha lifecycle evidence authority mismatch.")
        if payload.get("build_identity") != expected_build_identity:
            raise ValueError("Alpha lifecycle evidence belongs to another build.")
        if payload.get("source_revision") != expected_source_revision:
            raise ValueError("Alpha lifecycle evidence belongs to another source revision.")
        proofs_payload = payload.get("proofs")
        if not isinstance(proofs_payload, list) or len(proofs_payload) != len(REQUIRED_CHECKS):
            raise ValueError("Alpha lifecycle evidence proof set is invalid.")
        proofs: dict[str, AlphaLifecycleProof] = {}
        for item in proofs_payload:
            if not isinstance(item, dict) or set(item) != {"check_id", "evidence_id", "verified"}:
                raise ValueError("Alpha lifecycle proof shape is invalid.")
            if (
                not isinstance(item["check_id"], str)
                or not isinstance(item["evidence_id"], str)
                or item["verified"] is not True
            ):
                raise ValueError("Alpha lifecycle proof value is invalid.")
            proof = AlphaLifecycleProof(
                item["check_id"], item["evidence_id"], True
            )
            if proof.check_id in proofs:
                raise ValueError("Duplicate Alpha lifecycle proof.")
            proofs[proof.check_id] = proof
        digest = payload.get("artifact_sha256")
        if not isinstance(digest, str):
            raise ValueError("Alpha lifecycle evidence digest is missing.")
        unsigned = dict(payload)
        unsigned.pop("artifact_sha256", None)
        if _digest(unsigned) != digest:
            raise ValueError("Alpha lifecycle evidence digest mismatch.")
        return AlphaLifecycleEvidenceArtifact(
            str(payload["build_identity"]),
            str(payload["source_revision"]),
            str(payload["generated_at"]),
            proofs,
            digest,
        )


def _digest(payload: Mapping[str, object]) -> str:
    encoded = json.dumps(
        payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _validate_digest(value: str) -> None:
    if len(value) != 64 or any(character not in "0123456789abcdef" for character in value):
        raise ValueError("Alpha lifecycle artifact digest must be lowercase SHA-256.")
