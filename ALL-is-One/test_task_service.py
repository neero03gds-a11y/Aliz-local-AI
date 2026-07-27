from __future__ import annotations

from Core.storage import StorageInfo, StorageService, StorageStatus
from Core.task_service import TaskService, TaskStatus


class InMemoryBackend:
    def __init__(self) -> None:
        self.payload: bytes | None = None
        self._info = StorageInfo(StorageStatus.UNINITIALIZED)

    @property
    def info(self) -> StorageInfo:
        return self._info

    def open(self, *, create: bool) -> StorageInfo:
        if self.payload is None:
            if not create:
                self._info = StorageInfo(StorageStatus.UNINITIALIZED)
                return self._info
            self.payload = b'{"records":[]}'
            self._info = StorageInfo(StorageStatus.READY, "task-test-store", created=True)
            return self._info
        self._info = StorageInfo(StorageStatus.READY, "task-test-store")
        return self._info

    def load_payload(self) -> bytes:
        assert self.payload is not None
        return self.payload

    def save_payload(self, payload: bytes) -> None:
        self.payload = payload

    def close(self) -> None:
        self._info = StorageInfo(StorageStatus.CLOSED, self._info.store_id)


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


def test_task_service_restores_tasks_from_core_owned_persistent_storage() -> None:
    backend = InMemoryBackend()
    storage = StorageService(backend)
    assert storage.open(create=True).status is StorageStatus.READY

    first = TaskService()
    first.bind_persistent_storage(storage, owner_id="owner-1")
    created = first.create(
        "A helyi feladatlista ellenőrzése",
        source="local_web",
        steps=("Feladat rögzítése", "Visszaállítás ellenőrzése"),
    )
    first.transition(created.id, TaskStatus.ACTIVE)

    reopened_storage = StorageService(backend)
    assert reopened_storage.open(create=False).status is StorageStatus.READY
    restored = TaskService()
    restored.bind_persistent_storage(reopened_storage, owner_id="owner-1")
    restored.restore_from_records(reopened_storage.restore_records())

    task = restored.get(created.id)
    assert task is not None
    assert task.status is TaskStatus.ACTIVE
    assert task.steps == ("Feladat rögzítése", "Visszaállítás ellenőrzése")
    assert task.describe()["source"] == "local_web"


def test_task_service_deletes_the_persistent_record_only_on_an_explicit_request() -> None:
    backend = InMemoryBackend()
    storage = StorageService(backend)
    assert storage.open(create=True).status is StorageStatus.READY
    service = TaskService()
    service.bind_persistent_storage(storage, owner_id="owner-1")
    task = service.create("Törölhető feladat", source="local_web")

    deleted = service.delete(task.id)
    assert deleted == task
    assert service.all() == ()

    reopened_storage = StorageService(backend)
    assert reopened_storage.open(create=False).status is StorageStatus.READY
    restored = TaskService()
    restored.bind_persistent_storage(reopened_storage, owner_id="owner-1")
    restored.restore_from_records(reopened_storage.restore_records())
    assert restored.all() == ()
