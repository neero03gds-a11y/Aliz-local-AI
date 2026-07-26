"""Ephemeral, Core-owned task state without automation or provider authority."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


class TaskStatus(StrEnum):
    PLANNED = "planned"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass(frozen=True, slots=True)
class Task:
    """One explicit user goal; it conveys no operation or execution authority."""

    id: str
    title: str
    source: str
    status: TaskStatus
    created_at: datetime
    updated_at: datetime
    steps: tuple[str, ...] = ()
    metadata: Mapping[str, str] = field(default_factory=dict)

    MAX_TITLE_CHARACTERS = 300
    MAX_STEPS = 12

    def __post_init__(self) -> None:
        if not self.id.strip() or not self.title.strip() or not self.source.strip():
            raise ValueError("Tasks require an id, title and explicit source.")
        if len(self.title) > self.MAX_TITLE_CHARACTERS:
            raise ValueError("Task titles exceed the maximum length.")
        if len(self.steps) > self.MAX_STEPS or any(not step.strip() for step in self.steps):
            raise ValueError("Tasks require at most twelve non-blank step labels.")
        if self.created_at.tzinfo is None or self.updated_at.tzinfo is None:
            raise ValueError("Task timestamps must be timezone-aware.")
        if self.updated_at < self.created_at:
            raise ValueError("Task update time cannot precede creation.")
        if any(not key.strip() or not value.strip() for key, value in self.metadata.items()):
            raise ValueError("Task metadata requires non-blank string values.")
        object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "task_id": self.id,
                "title": self.title,
                "source": self.source,
                "status": self.status.value,
                "created_at": self.created_at.isoformat(),
                "updated_at": self.updated_at.isoformat(),
                "steps": self.steps,
                "metadata": dict(self.metadata),
            }
        )


class TaskService:
    """Keep a bounded local task list for the current Core lifecycle only."""

    _MAX_TASKS = 50

    def __init__(self) -> None:
        self._tasks: dict[str, Task] = {}
        self._lock = RLock()

    def create(
        self,
        title: str,
        *,
        source: str,
        steps: tuple[str, ...] = (),
        metadata: Mapping[str, str] | None = None,
    ) -> Task:
        if not title.strip() or not source.strip():
            raise ValueError("Task creation requires a title and explicit source.")
        now = datetime.now(timezone.utc)
        task = Task(str(uuid4()), title.strip(), source.strip(), TaskStatus.PLANNED, now, now, steps, metadata or {})
        with self._lock:
            if len(self._tasks) >= self._MAX_TASKS:
                raise RuntimeError("The current Core task limit has been reached.")
            self._tasks[task.id] = task
        return task

    def transition(self, task_id: str, status: TaskStatus) -> Task:
        with self._lock:
            task = self._tasks.get(task_id)
            if task is None:
                raise ValueError("The requested task is not available in this Core lifecycle.")
            if task.status in {TaskStatus.COMPLETED, TaskStatus.CANCELLED}:
                raise ValueError("A completed or cancelled task cannot be changed.")
            if task.status is status:
                return task
            if task.status is TaskStatus.PLANNED and status not in {TaskStatus.ACTIVE, TaskStatus.CANCELLED}:
                raise ValueError("A planned task may only become active or cancelled.")
            if task.status is TaskStatus.ACTIVE and status not in {TaskStatus.COMPLETED, TaskStatus.CANCELLED}:
                raise ValueError("An active task may only become completed or cancelled.")
            updated = replace(task, status=status, updated_at=datetime.now(timezone.utc))
            self._tasks[task_id] = updated
            return updated

    def get(self, task_id: str) -> Task | None:
        with self._lock:
            return self._tasks.get(task_id)

    def all(self) -> tuple[Task, ...]:
        with self._lock:
            return tuple(sorted(self._tasks.values(), key=lambda task: task.created_at))

    def clear(self) -> None:
        with self._lock:
            self._tasks.clear()
