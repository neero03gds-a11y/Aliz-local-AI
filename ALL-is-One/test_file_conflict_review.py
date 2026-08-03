from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.core import Core
from Core.file_conflict_review import (
    FileConflictChoice,
    FileConflictResolutionStatus,
    FileConflictReviewService,
    FileTargetCandidate,
)
from test_core import FakePlatform, _constitution, _engine_runtime


def _service_review(service: FileConflictReviewService, *, now: datetime | None = None):
    return service.prepare(
        owner_id="owner-1",
        source_path="/Users/test/source.txt",
        conflicting_target_path="/Users/test/target.txt",
        item_kind="file",
        candidates=(
            FileTargetCandidate("/Users/test/target copy.txt", True),
            FileTargetCandidate("/Users/test/target 2.txt", False, "platform_collision"),
        ),
        now=now,
    )


def test_review_is_payloadless_no_overwrite_and_selects_one_exact_alternate() -> None:
    service = FileConflictReviewService()
    review = _service_review(service)
    description = review.describe()

    assert description["schema"] == "file_conflict_review.v1"
    assert description["overwrite_allowed"] is False
    assert "overwrite" not in description["choices"]
    rejected = service.resolve(
        review.id, owner_id="owner-1", choice=FileConflictChoice.USE_ALTERNATE,
        selected_path="/Users/test/target 2.txt",
    )
    assert rejected.status is FileConflictResolutionStatus.NOT_AVAILABLE
    selected = service.resolve(
        review.id, owner_id="owner-1", choice=FileConflictChoice.USE_ALTERNATE,
        selected_path="/Users/test/target copy.txt",
    )
    assert selected.status is FileConflictResolutionStatus.SELECTED
    assert selected.selected_path == "/Users/test/target copy.txt"
    assert service.resolve(
        review.id, owner_id="owner-1", choice=FileConflictChoice.CANCEL,
    ).status is FileConflictResolutionStatus.ALREADY_RESOLVED


def test_review_is_owner_bound_cancellable_and_expires() -> None:
    created = datetime.now(timezone.utc)
    service = FileConflictReviewService(ttl=timedelta(seconds=30))
    review = _service_review(service, now=created)
    mismatch = service.resolve(
        review.id, owner_id="other", choice=FileConflictChoice.CANCEL, now=created,
    )
    assert mismatch.status is FileConflictResolutionStatus.OWNER_MISMATCH
    expired = service.resolve(
        review.id, owner_id="owner-1", choice=FileConflictChoice.CANCEL,
        now=created + timedelta(seconds=31),
    )
    assert expired.status is FileConflictResolutionStatus.EXPIRED

    second = _service_review(service, now=created)
    cancelled = service.resolve(
        second.id, owner_id="owner-1", choice=FileConflictChoice.CANCEL, now=created,
    )
    assert cancelled.status is FileConflictResolutionStatus.CANCELLED


def test_core_exposes_review_without_turning_selection_into_authority() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))
        review = core.prepare_file_conflict_review(
            owner_id="owner-1",
            source_path="/Users/test/source",
            conflicting_target_path="/Users/test/target",
            item_kind="folder",
            candidates=(FileTargetCandidate("/Users/test/target copy", True),),
        )
        resolution = core.resolve_file_conflict_review(
            review.id,
            owner_id="owner-1",
            choice=FileConflictChoice.USE_ALTERNATE,
            selected_path="/Users/test/target copy",
        )
        assert resolution.status is FileConflictResolutionStatus.SELECTED
        assert core.action_executions == ()
        core.stop()
