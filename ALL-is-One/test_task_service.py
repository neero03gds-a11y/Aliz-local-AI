from __future__ import annotations

from Core.task_service import TaskService, TaskStatus


def test_task_service_keeps_an_explicit_non_automated_lifecycle() -> None:
    service = TaskService()
    task = service.create(
        "Integration Catalog áttekintése",
        source="local_web",
        steps=("Katalógus ellenőrzése", "Felhasználói visszajelzés"),
    )

    assert task.status is TaskStatus.PLANNED
    assert service.get(task.id) == task
    active = service.transition(task.id, TaskStatus.ACTIVE)
    completed = service.transition(task.id, TaskStatus.COMPLETED)
    assert active.status is TaskStatus.ACTIVE
    assert completed.status is TaskStatus.COMPLETED
    assert service.all() == (completed,)


def test_task_service_rejects_invalid_or_terminal_transitions() -> None:
    service = TaskService()
    task = service.create("Egy feladat", source="test")

    try:
        service.transition(task.id, TaskStatus.COMPLETED)
    except ValueError as error:
        assert "planned" in str(error)
    else:
        raise AssertionError("A planned task cannot complete without activation.")

    service.transition(task.id, TaskStatus.CANCELLED)
    try:
        service.transition(task.id, TaskStatus.ACTIVE)
    except ValueError as error:
        assert "completed or cancelled" in str(error)
    else:
        raise AssertionError("A cancelled task must remain terminal.")
