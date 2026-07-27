"""Core-owned task state with an optional encrypted persistent record boundary."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from enum import StrEnum
from threading import RLock
from types import MappingProxyType
from typing import Iterable, Mapping
from uuid import uuid4

from Core.records import (
    AccessScope,
    CoreRecord,
    Provenance,
    RecordMetadata,
    RecordType,
    Retention,
    Sensitivity,
    StateRecord,
)
from Core.storage import StorageService, StorageStatus


class TaskStatus(StrEnum):
    PLANNED = "planned"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskPersistenceError(RuntimeError):
    """Raised when a canonical task record cannot be safely restored or saved."""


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

    def persistent_payload(self) -> Mapping[str, object]:
        """Return the bounded, provider-free content of one canonical task record."""
        return MappingProxyType(
            {
                "schema": "task.v1",
                "task_id": self.id,
                "title": self.title,
                "source": self.source,
                "status": self.status.value,
                "created_at": self.created_at.isoformat(),
                "updated_at": self.updated_at.isoformat(),
                "steps": list(self.steps),
                "metadata": dict(self.metadata),
            }
        )

    @classmethod
    def from_persistent_payload(cls, payload: Mapping[str, object]) -> "Task":
        """Restore a task only from the exact, versioned Core record schema."""
        try:
            if payload.get("schema") != "task.v1":
                raise ValueError("The task record schema is not supported.")
            task_id = _required_string(payload, "task_id")
            title = _required_string(payload, "title")
            source = _required_string(payload, "source")
            status = TaskStatus(_required_string(payload, "status"))
            created_at = _parse_timestamp(_required_string(payload, "created_at"))
            updated_at = _parse_timestamp(_required_string(payload, "updated_at"))
            steps_value = payload.get("steps", ())
            metadata_value = payload.get("metadata", {})
            if not isinstance(steps_value, list) or not all(isinstance(step, str) for step in steps_value):
                raise ValueError("Task steps must be a list of strings.")
            if not isinstance(metadata_value, Mapping) or not all(
                isinstance(key, str) and isinstance(value, str) for key, value in metadata_value.items()
            ):
                raise ValueError("Task metadata must be a string mapping.")
            return cls(task_id, title, source, status, created_at, updated_at, tuple(steps_value), metadata_value)
        except (TypeError, ValueError) as error:
            raise TaskPersistenceError(f"The persistent task record is invalid: {error}") from error


class TaskService:
    """Keep bounded task state; persistence is available only through Core Storage."""

    _MAX_TASKS = 50

    def __init__(self) -> None:
        self._tasks: dict[str, Task] = {}
        self._lock = RLock()
        self._storage: StorageService | None = None
        self._owner_id: str | None = None

    def bind_persistent_storage(self, storage: StorageService, *, owner_id: str) -> None:
        """Bind this service to the already-open, Core-governed encrypted store."""
        if storage.info.status is not StorageStatus.READY:
            raise TaskPersistenceError("Persistent task storage is not ready.")
        if not owner_id.strip():
            raise ValueError("Persistent tasks require the configured owner identity.")
        with self._lock:
            self._storage = storage
            self._owner_id = owner_id

    def unbind_persistent_storage(self) -> None:
        """Forget a previous lifecycle binding; records remain in canonical Storage."""
        with self._lock:
            self._storage = None
            self._owner_id = None

    def restore_from_records(self, records: Iterable[CoreRecord]) -> None:
        """Replace in-memory tasks with verified task records from canonical Storage."""
        restored: dict[str, Task] = {}
        for record in records:
            if not isinstance(record, StateRecord) or record.payload.get("schema") != "task.v1":
                continue
            task = Task.from_persistent_payload(record.payload)
            if task.id != record.metadata.id:
                raise TaskPersistenceError("Persistent task id does not match its record id.")
            if task.id in restored:
                raise TaskPersistenceError("Persistent task records contain a duplicate task id.")
            restored[task.id] = task
        if len(restored) > self._MAX_TASKS:
            raise TaskPersistenceError("Persistent task records exceed the Core task limit.")
        with self._lock:
            self._tasks = restored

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
            self._persist(task)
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
            self._persist(updated)
            self._tasks[task_id] = updated
            return updated

    def get(self, task_id: str) -> Task | None:
        with self._lock:
            return self._tasks.get(task_id)

    def delete(self, task_id: str) -> Task:
        """Permanently remove one task only after an explicit caller request."""
        with self._lock:
            task = self._tasks.get(task_id)
            if task is None:
                raise ValueError("The requested task is not available in this Core lifecycle.")
            if self._storage is not None:
                try:
                    if not self._storage.delete_record(task.id):
                        raise TaskPersistenceError("The canonical task record is unavailable for deletion.")
                except TaskPersistenceError:
                    raise
                except Exception as error:
                    raise TaskPersistenceError(
                        f"The task could not be removed from canonical Storage: {error}"
                    ) from error
            del self._tasks[task.id]
            return task

    def all(self) -> tuple[Task, ...]:
        with self._lock:
            return tuple(sorted(self._tasks.values(), key=lambda task: task.created_at))

    def clear(self) -> None:
        """Clear only the current in-memory view; canonical records are never deleted implicitly."""
        with self._lock:
            self._tasks.clear()

    def _persist(self, task: Task) -> None:
        if self._storage is None or self._owner_id is None:
            return
        record = StateRecord(
            RecordMetadata(
                RecordType.STATE,
                self._owner_id,
                "task_service",
                Sensitivity.PERSONAL,
                Retention.UNTIL_DELETED,
                Provenance("explicit_task", origin_id=task.id),
                AccessScope.PRIVATE,
                id=task.id,
                created_at=task.created_at,
            ),
            task.persistent_payload(),
            task.updated_at,
        )
        try:
            self._storage.save_record(record)
        except Exception as error:
            raise TaskPersistenceError(f"The task could not be saved to canonical Storage: {error}") from error


def _required_string(payload: Mapping[str, object], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Task field '{key}' must be a non-blank string.")
    return value


def _parse_timestamp(value: str) -> datetime:
    timestamp = datetime.fromisoformat(value)
    if timestamp.tzinfo is None:
        raise ValueError("Task timestamps must be timezone-aware.")
    return timestamp
