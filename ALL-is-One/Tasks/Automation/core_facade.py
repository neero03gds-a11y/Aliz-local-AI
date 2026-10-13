"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from Core.task_service import Task, TaskStatus
from Core.lifecycle_state import CoreState


class TaskCoreFacade:
    def create_task(self, title: str, *, source: str, steps: tuple[str, ...] = ()) -> Task:
        """Create a local task record; it neither plans work with AI nor executes it."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can create tasks only in READY state.")
        return self._tasks.create(title, source=source, steps=steps)

    def transition_task(self, task_id: str, status: TaskStatus) -> Task:
        """Apply an explicit lifecycle change to one current-lifecycle task."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can change tasks only in READY state.")
        return self._tasks.transition(task_id, status)

    def complete_task_with_outcome(self, task_id: str, *, summary: str, source: str) -> Task:
        """Close one active task with an explicit local outcome; no work is executed."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can complete tasks only in READY state.")
        return self._tasks.complete_with_outcome(task_id, summary=summary, source=source)

    def delete_task(self, task_id: str) -> Task:
        """Permanently remove one explicit task; this never invokes an Integration."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can delete tasks only in READY state.")
        return self._tasks.delete(task_id)

    def describe_tasks(self, *, locale: str = "hu-HU") -> tuple[dict[str, object], ...]:
        """Return the local task list restored from canonical Storage when available."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can describe tasks only in READY state.")
        return tuple(dict(task.describe(locale)) for task in self._tasks.all())
