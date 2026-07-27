"""Core-owned, bounded task context for a later explicit provider request.

Task context is neither Memory nor a workspace export.  It is an ephemeral,
source-labelled selection of facts that the Core may later attach to one
explicit task after the relevant data-sharing policy has permitted it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


class TaskContextScope(StrEnum):
    """The type of fact, not a permission to obtain more facts."""

    SYSTEM = "system"
    SESSION = "session"
    WORKSPACE = "workspace"


class TaskContextSensitivity(StrEnum):
    """A conservative label used before remote-transfer policy is implemented."""

    PUBLIC = "public"
    LOCAL = "local"
    SENSITIVE = "sensitive"


class TaskContextReviewStatus(StrEnum):
    """A narrow consent lifecycle, separate from authentication and policy."""

    PREPARED = "prepared"
    APPROVED = "approved"
    NOT_FOUND = "not_found"
    EXPIRED = "expired"
    TARGET_MISMATCH = "target_mismatch"
    ALREADY_CONSUMED = "already_consumed"


@dataclass(frozen=True, slots=True)
class TaskContextFact:
    """One already-known fact with an explicit source and sensitivity label."""

    key: str
    value: str
    source: str
    scope: TaskContextScope
    sensitivity: TaskContextSensitivity = TaskContextSensitivity.LOCAL

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.key, self.value, self.source)):
            raise ValueError("Task context facts require non-blank key, value and source.")


@dataclass(frozen=True, slots=True)
class TaskContextPack:
    """A small immutable set of task facts, deliberately non-transmitting by default."""

    task_id: str
    facts: tuple[TaskContextFact, ...]
    metadata: Mapping[str, str] = field(default_factory=dict)

    MAX_FACTS = 12
    MAX_VALUE_CHARACTERS = 2_000

    def __post_init__(self) -> None:
        if not self.task_id.strip():
            raise ValueError("A Task Context Pack requires a task identifier.")
        if not self.facts:
            raise ValueError("A Task Context Pack requires at least one fact.")
        if len(self.facts) > self.MAX_FACTS:
            raise ValueError("A Task Context Pack exceeds the fact limit.")
        if len({fact.key for fact in self.facts}) != len(self.facts):
            raise ValueError("Task Context Pack fact keys must be unique.")
        if sum(len(fact.value) for fact in self.facts) > self.MAX_VALUE_CHARACTERS:
            raise ValueError("A Task Context Pack exceeds the value-size limit.")
        if any(not key.strip() or not value.strip() for key, value in self.metadata.items()):
            raise ValueError("Task Context Pack metadata requires non-blank strings.")
        object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    @property
    def contains_sensitive_facts(self) -> bool:
        return any(fact.sensitivity is TaskContextSensitivity.SENSITIVE for fact in self.facts)

    def diagnostic(self) -> Mapping[str, object]:
        """Return labels and counts only; values remain absent from diagnostics."""
        return MappingProxyType(
            {
                "task_id": self.task_id,
                "fact_count": len(self.facts),
                "scopes": tuple(sorted({fact.scope.value for fact in self.facts})),
                "sensitivities": tuple(sorted({fact.sensitivity.value for fact in self.facts})),
                "contains_sensitive_facts": self.contains_sensitive_facts,
                "metadata": dict(self.metadata),
            }
        )

    def display_facts(self) -> tuple[Mapping[str, str], ...]:
        """Return exact, already-screened facts for an explicit local review UI."""
        if self.contains_sensitive_facts:
            raise ValueError("Sensitive Task Context facts cannot be displayed for provider review.")
        return tuple(
            MappingProxyType(
                {
                    "key": fact.key,
                    "value": fact.value,
                    "source": fact.source,
                    "scope": fact.scope.value,
                    "sensitivity": fact.sensitivity.value,
                }
            )
            for fact in self.facts
        )

    def render_for_provider(self) -> str:
        """Render an explicit pack; caller must enforce transmission policy first."""
        if self.contains_sensitive_facts:
            raise ValueError("Sensitive Task Context facts cannot be rendered for a provider.")
        rendered = "\n".join(
            f"- {fact.key} [{fact.scope.value}; source: {fact.source}]: {fact.value}"
            for fact in self.facts
        )
        return (
            "Verified Task Context (Core-selected facts; scope is limited to this task):\n"
            f"task_id: {self.task_id}\n{rendered}"
        )


@dataclass(frozen=True, slots=True)
class TaskContextReview:
    """A displayed, expiring proposal to attach one exact pack to one provider call."""

    review_id: str
    pack: TaskContextPack
    provider_id: str
    model: str
    expires_at: datetime
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.review_id.strip() or not self.provider_id.strip() or not self.model.strip():
            raise ValueError("A Task Context Review requires an id, provider and model.")
        if self.created_at.tzinfo is None or self.expires_at.tzinfo is None:
            raise ValueError("Task Context Review timestamps must be timezone-aware.")
        if self.expires_at <= self.created_at:
            raise ValueError("A Task Context Review expiry must be after its creation.")

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "review_id": self.review_id,
                "provider_id": self.provider_id,
                "model": self.model,
                "expires_at": self.expires_at.isoformat(),
                "task_context": dict(self.pack.diagnostic()),
            }
        )

    def display(self) -> Mapping[str, object]:
        """The exact, human-reviewable data proposed for one provider request."""
        return MappingProxyType(
            {
                "review_id": self.review_id,
                "provider_id": self.provider_id,
                "model": self.model,
                "expires_at": self.expires_at.isoformat(),
                "task_id": self.pack.task_id,
                "facts": self.pack.display_facts(),
            }
        )


@dataclass(frozen=True, slots=True)
class TaskContextReviewDecision:
    """Result of approving a prepared context review."""

    status: TaskContextReviewStatus
    reason: str
    review: TaskContextReview | None = None

    @property
    def is_approved(self) -> bool:
        return self.status is TaskContextReviewStatus.APPROVED


class TaskContextReviewService:
    """Keep bounded context consent local, short-lived and single-use.

    The service does not transmit a pack and does not authenticate a user. A
    caller still needs the provider-security boundary for remote transmission.
    """

    _TTL = timedelta(minutes=5)

    def __init__(self) -> None:
        self._reviews: dict[str, TaskContextReview] = {}
        self._consumed: set[str] = set()
        self._lock = RLock()

    def prepare(self, pack: TaskContextPack, *, provider_id: str, model: str) -> TaskContextReview:
        if pack.contains_sensitive_facts:
            raise ValueError("Sensitive Task Context cannot be prepared for provider review.")
        if not provider_id.strip() or not model.strip():
            raise ValueError("Task Context Review requires an explicit provider and model.")
        now = datetime.now(timezone.utc)
        review = TaskContextReview(str(uuid4()), pack, provider_id, model, now + self._TTL, now)
        with self._lock:
            self._reviews[review.review_id] = review
        return review

    def approve(
        self, review_id: str, *, provider_id: str, model: str
    ) -> TaskContextReviewDecision:
        """Approve only the exact displayed review and selected provider target."""
        with self._lock:
            review = self._reviews.get(review_id)
            if review is None:
                return TaskContextReviewDecision(
                    TaskContextReviewStatus.NOT_FOUND,
                    "No pending Task Context Review matches this request.",
                )
            if review_id in self._consumed:
                return TaskContextReviewDecision(
                    TaskContextReviewStatus.ALREADY_CONSUMED,
                    "This Task Context Review has already been consumed.",
                    review,
                )
            if datetime.now(timezone.utc) >= review.expires_at:
                self._reviews.pop(review_id, None)
                return TaskContextReviewDecision(
                    TaskContextReviewStatus.EXPIRED,
                    "This Task Context Review has expired.",
                    review,
                )
            if review.provider_id != provider_id or review.model != model:
                return TaskContextReviewDecision(
                    TaskContextReviewStatus.TARGET_MISMATCH,
                    "The selected provider or model does not match the reviewed Task Context.",
                    review,
                )
            self._consumed.add(review_id)
            return TaskContextReviewDecision(
                TaskContextReviewStatus.APPROVED,
                "The exact reviewed Task Context is approved for this one provider request.",
                review,
            )

    def pending_count(self, *, now: datetime | None = None) -> int:
        """Return the number of unconsumed, unexpired local review requests.

        This exposes no Context fact, provider choice or review identifier.  It
        is useful for a later status surface without turning Context into a
        persistent queue or a provider-visible record.
        """
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("Task Context review time must be timezone-aware.")
        with self._lock:
            return sum(
                1
                for review_id, review in self._reviews.items()
                if review_id not in self._consumed and moment < review.expires_at
            )

    def clear(self) -> None:
        """Discard all local, unpersisted review state when the Core stops."""
        with self._lock:
            self._reviews.clear()
            self._consumed.clear()
