from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.Identity.local_owner import LocalOwnerIdentityService, LocalOwnerStatus
from Core.storage import StorageInfo, StorageService, StorageStatus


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
            self._info = StorageInfo(StorageStatus.READY, "test-store", created=True)
            return self._info
        self._info = StorageInfo(StorageStatus.READY, "test-store")
        return self._info

    def load_payload(self) -> bytes:
        assert self.payload is not None
        return self.payload

    def save_payload(self, payload: bytes) -> None:
        self.payload = payload

    def close(self) -> None:
        self._info = StorageInfo(StorageStatus.CLOSED, self._info.store_id)


def test_owner_initialization_is_explicit_and_survives_a_runtime_reconstruction() -> None:
    backend = InMemoryBackend()
    first = LocalOwnerIdentityService(StorageService(backend))

    assert first.load().status is LocalOwnerStatus.UNINITIALIZED
    configured = first.initialize("Gábor")
    assert configured.status is LocalOwnerStatus.READY
    assert configured.identities.owner.display_name == "Gábor"
    assert configured.security.owner_ids == (configured.identities.owner.id,)

    restored = LocalOwnerIdentityService(StorageService(backend)).load()
    assert restored.status is LocalOwnerStatus.READY
    assert restored.identities.owner == configured.identities.owner
    assert restored.security.owner_ids == (configured.identities.owner.id,)


def test_owner_initialization_does_not_overwrite_an_existing_owner() -> None:
    backend = InMemoryBackend()
    service = LocalOwnerIdentityService(StorageService(backend))
    service.initialize("Első tulajdonos")

    try:
        service.initialize("Második tulajdonos")
    except RuntimeError as error:
        assert "already configured" in str(error)
    else:
        raise AssertionError("The initial local owner must not be overwritten.")


def test_invalid_owner_payload_is_reported_without_replacing_it() -> None:
    backend = InMemoryBackend()
    service = LocalOwnerIdentityService(StorageService(backend))
    service.initialize("Tulajdonos")
    assert backend.payload is not None
    original = backend.payload
    backend.payload = original.replace(b'"role":"owner"', b'"role":"minor"')

    result = LocalOwnerIdentityService(StorageService(backend)).load()
    assert result.status is LocalOwnerStatus.INVALID
    assert backend.payload != original
