"""One-use, owner-bound review for no-overwrite file target conflicts."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


class FileConflictChoice(StrEnum):
    CANCEL = "cancel"
    USE_ALTERNATE = "use_alternate"


class FileConflictResolutionStatus(StrEnum):
    CANCELLED = "cancelled"
    SELECTED = "selected"
    NOT_AVAILABLE = "not_available"
    EXPIRED = "expired"
    ALREADY_RESOLVED = "already_resolved"
    OWNER_MISMATCH = "owner_mismatch"


@dataclass(frozen=True, slots=True)
class FileTargetCandidate:
    path: str
    available: bool
    reason: str = "platform_candidate"

    def __post_init__(self) -> None:
        if not self.path.strip() or not self.reason.strip():
            raise ValueError("File target candidates require an exact path and source reason.")


@dataclass(frozen=True, slots=True)
class FileConflictReview:
    id: str
    owner_id: str
    source_path: str
    conflicting_target_path: str
    item_kind: str
    candidates: tuple[FileTargetCandidate, ...]
    created_at: datetime
    expires_at: datetime

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType({
            "schema": "file_conflict_review.v1",
            "review_id": self.id,
            "source_path": self.source_path,
            "conflicting_target_path": self.conflicting_target_path,
            "item_kind": self.item_kind,
            "overwrite_allowed": False,
            "choices": tuple(choice.value for choice in FileConflictChoice),
            "candidates": tuple(
                MappingProxyType({
                    "path": candidate.path,
                    "available": candidate.available,
                    "reason": candidate.reason,
                })
                for candidate in self.candidates
            ),
            "expires_at": self.expires_at.isoformat(),
        })


@dataclass(frozen=True, slots=True)
class FileConflictResolution:
    review_id: str
    status: FileConflictResolutionStatus
    selected_path: str | None = None
    reason: str | None = None


class FileConflictReviewService:
    DEFAULT_TTL = timedelta(minutes=10)

    def __init__(self, *, ttl: timedelta | None = None) -> None:
        self._ttl = ttl or self.DEFAULT_TTL
        if self._ttl <= timedelta(0):
            raise ValueError("File conflict review TTL must be positive.")
        self._pending: dict[str, FileConflictReview] = {}
        self._resolved: set[str] = set()

    def prepare(
        self,
        *,
        owner_id: str,
        source_path: str,
        conflicting_target_path: str,
        item_kind: str,
        candidates: tuple[FileTargetCandidate, ...],
        now: datetime | None = None,
    ) -> FileConflictReview:
        if not all(value.strip() for value in (owner_id, source_path, conflicting_target_path)):
            raise ValueError("File conflict review requires owner, source and conflicting target.")
        if item_kind not in ("file", "folder"):
            raise ValueError("File conflict review supports only file or folder targets.")
        available_paths = [candidate.path for candidate in candidates if candidate.available]
        if not available_paths or len(set(available_paths)) != len(available_paths):
            raise ValueError("File conflict review needs unique available alternate targets.")
        if conflicting_target_path in available_paths:
            raise ValueError("The conflicting path cannot be offered as an available alternate.")
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("File conflict review time must be timezone-aware.")
        review = FileConflictReview(
            str(uuid4()), owner_id, source_path, conflicting_target_path, item_kind,
            candidates, moment, moment + self._ttl,
        )
        self._pending[review.id] = review
        return review

    def resolve(
        self,
        review_id: str,
        *,
        owner_id: str,
        choice: FileConflictChoice,
        selected_path: str | None = None,
        now: datetime | None = None,
    ) -> FileConflictResolution:
        if review_id in self._resolved:
            return FileConflictResolution(review_id, FileConflictResolutionStatus.ALREADY_RESOLVED)
        review = self._pending.get(review_id)
        if review is None:
            return FileConflictResolution(review_id, FileConflictResolutionStatus.NOT_AVAILABLE)
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("File conflict resolution time must be timezone-aware.")
        if moment >= review.expires_at:
            self._pending.pop(review_id, None)
            return FileConflictResolution(review_id, FileConflictResolutionStatus.EXPIRED)
        if owner_id != review.owner_id:
            return FileConflictResolution(review_id, FileConflictResolutionStatus.OWNER_MISMATCH)
        if choice is FileConflictChoice.CANCEL:
            self._finish(review_id)
            return FileConflictResolution(review_id, FileConflictResolutionStatus.CANCELLED)
        available = {item.path for item in review.candidates if item.available}
        if selected_path not in available:
            return FileConflictResolution(
                review_id, FileConflictResolutionStatus.NOT_AVAILABLE,
                reason="selected_path_not_available",
            )
        self._finish(review_id)
        return FileConflictResolution(
            review_id, FileConflictResolutionStatus.SELECTED, selected_path=selected_path,
        )

    def _finish(self, review_id: str) -> None:
        self._pending.pop(review_id, None)
        self._resolved.add(review_id)
