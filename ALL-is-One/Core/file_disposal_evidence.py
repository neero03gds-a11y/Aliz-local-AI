"""One-use, owner-bound evidence for recoverable file disposal."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from threading import RLock
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class FileDisposalEvidence:
    id: str
    owner_id: str
    original_path: str
    recycled_content_path: str
    recycled_metadata_path: str

    def parameters(self) -> Mapping[str, str]:
        return MappingProxyType({
            "evidence_id": self.id,
            "original_path": self.original_path,
            "recycled_content_path": self.recycled_content_path,
            "recycled_metadata_path": self.recycled_metadata_path,
        })


class FileDisposalEvidenceStatus(StrEnum):
    CONSUMABLE = "consumable"
    UNKNOWN = "unknown"
    OWNER_MISMATCH = "owner_mismatch"
    PATH_MISMATCH = "path_mismatch"
    ALREADY_CONSUMED = "already_consumed"


class FileDisposalEvidenceRegistry:
    """Keep disposal evidence local, exact and consumable only once."""

    def __init__(self) -> None:
        self._evidence: dict[str, FileDisposalEvidence] = {}
        self._consumed: set[str] = set()
        self._lock = RLock()

    def issue(
        self, *, owner_id: str, original_path: Path,
        recycled_content_path: Path, recycled_metadata_path: Path,
    ) -> FileDisposalEvidence:
        if not owner_id.strip():
            raise ValueError("Disposal evidence requires an owner.")
        evidence = FileDisposalEvidence(
            uuid4().hex, owner_id, str(original_path),
            str(recycled_content_path), str(recycled_metadata_path),
        )
        with self._lock:
            self._evidence[evidence.id] = evidence
        return evidence

    def preview(self, evidence_id: str, *, owner_id: str) -> FileDisposalEvidence:
        with self._lock:
            evidence = self._evidence.get(evidence_id)
            if evidence is None:
                raise ValueError("Restore requires known ALL-is-One disposal evidence.")
            if evidence.id in self._consumed:
                raise ValueError("The disposal evidence was already consumed.")
            if evidence.owner_id != owner_id:
                raise ValueError("The disposal evidence belongs to another owner.")
            return evidence

    def consume(
        self, evidence_id: str, *, owner_id: str, original_path: str,
    ) -> tuple[FileDisposalEvidenceStatus, FileDisposalEvidence | None]:
        with self._lock:
            evidence = self._evidence.get(evidence_id)
            if evidence is None:
                return FileDisposalEvidenceStatus.UNKNOWN, None
            if evidence.id in self._consumed:
                return FileDisposalEvidenceStatus.ALREADY_CONSUMED, None
            if evidence.owner_id != owner_id:
                return FileDisposalEvidenceStatus.OWNER_MISMATCH, None
            if evidence.original_path != original_path:
                return FileDisposalEvidenceStatus.PATH_MISMATCH, None
            self._consumed.add(evidence.id)
            return FileDisposalEvidenceStatus.CONSUMABLE, evidence

    def require_consumed_match(
        self, evidence_id: str, *, owner_id: str, parameters: Mapping[str, str]
    ) -> FileDisposalEvidence:
        with self._lock:
            evidence = self._evidence.get(evidence_id)
            if evidence is None or evidence.id not in self._consumed:
                raise ValueError("Restore requires consumed ALL-is-One disposal evidence.")
            if evidence.owner_id != owner_id:
                raise ValueError("The consumed disposal evidence belongs to another owner.")
            if dict(evidence.parameters()) != {
                key: parameters.get(key, "") for key in evidence.parameters()
            }:
                raise ValueError("The restore action does not match its disposal evidence.")
            return evidence
