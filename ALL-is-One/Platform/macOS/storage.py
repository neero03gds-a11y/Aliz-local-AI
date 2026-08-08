"""macOS encrypted-store adapter backed by Keychain Services."""

from __future__ import annotations

import base64
import json
import os
import platform
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Protocol
from uuid import uuid4

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from Core.storage import StorageError, StorageInfo, StorageProtectedError, StorageStatus


class KeyStore(Protocol):
    """Small-secret platform keystore boundary."""

    def get(self, store_id: str) -> bytes | None: ...

    def set(self, store_id: str, key: bytes) -> None: ...

    def delete(self, store_id: str) -> None: ...


class MacOSKeychainKeyStore:
    """Store a 256-bit data key in the current macOS user's Keychain."""

    _SERVICE = "org.allisone.storage.data-key"

    def __init__(
        self,
        swift_binary: str | None = None,
        *,
        service: str | None = None,
        swift_compiler: str | None = None,
        helper_cache: str | Path | None = None,
    ) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._swift_compiler = swift_compiler or shutil.which("swiftc")
        self._service = service or self._SERVICE
        self._helper_cache = Path(helper_cache).expanduser() if helper_cache else (
            Path.home()
            / "Library"
            / "Caches"
            / "ALL-is-One"
            / "helpers"
            / "storage-keychain-v1"
        )

    def get(self, store_id: str) -> bytes | None:
        return self.get_value(store_id)

    def set(self, store_id: str, key: bytes) -> None:
        _validate_key(key)
        self.set_value(store_id, key)

    def get_value(self, account: str) -> bytes | None:
        """Read arbitrary secret bytes for a platform-owned, distinct service."""
        response = self._call("get", account)
        if not response["found"]:
            return None
        return base64.b64decode(response["value"], validate=True)

    def set_value(self, account: str, value: bytes) -> None:
        """Write arbitrary secret bytes; callers own their value validation."""
        self._call("set", account, base64.b64encode(value).decode("ascii"))

    def delete(self, store_id: str) -> None:
        self._call("delete", store_id)

    def _call(self, operation: str, store_id: str, value: str | None = None) -> dict[str, object]:
        if platform.system() != "Darwin":
            raise RuntimeError("MacOSKeychainKeyStore can run only on macOS.")
        command = self._helper_command()
        request: dict[str, str] = {
            "operation": operation,
            "service": self._service,
            "account": store_id,
        }
        if value is not None:
            request["value"] = value
        completed = subprocess.run(
            command,
            input=json.dumps(request),
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or "The macOS Keychain helper failed.")
        try:
            response = json.loads(completed.stdout)
        except json.JSONDecodeError as error:
            raise RuntimeError("The macOS Keychain helper returned invalid output.") from error
        if not isinstance(response, dict) or response.get("ok") is not True:
            raise RuntimeError(str(response.get("error", "The macOS Keychain operation failed.")))
        return response

    def _helper_command(self) -> list[str]:
        """Prefer one cached native helper over interpreting Swift at every launch."""
        source = self._helper_path()
        executable = self._helper_cache
        if self._swift_compiler is not None:
            source_modified = source.stat().st_mtime_ns
            if not executable.is_file() or executable.stat().st_mtime_ns < source_modified:
                executable.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
                temporary = executable.with_name(f".{executable.name}.{uuid4().hex}.tmp")
                try:
                    completed = subprocess.run(
                        [self._swift_compiler, str(source), "-o", str(temporary)],
                        capture_output=True,
                        text=True,
                        check=False,
                        timeout=120,
                    )
                    if completed.returncode != 0:
                        raise RuntimeError(
                            completed.stderr.strip()
                            or "The macOS Keychain helper could not be compiled."
                        )
                    temporary.chmod(0o700)
                    os.replace(temporary, executable)
                finally:
                    temporary.unlink(missing_ok=True)
            return [str(executable)]
        if self._swift_binary is not None:
            return [self._swift_binary, str(source)]
        raise RuntimeError("Swift or swiftc is required for the macOS Keychain adapter.")

    @staticmethod
    def _helper_path() -> Path:
        return Path(__file__).with_name("storage_keychain.swift")


class MacOSEncryptedStoreBackend:
    """One encrypted local store with authenticated header and atomic replacement."""

    _MAGIC = "ALLIS_STORE"
    _FORMAT_VERSION = 1

    def __init__(
        self,
        path: str | Path,
        key_store: KeyStore | None = None,
        *,
        platform_name: str | None = None,
    ) -> None:
        if (platform_name or platform.system()) != "Darwin":
            raise RuntimeError("MacOSEncryptedStoreBackend can run only on macOS.")
        self._path = Path(path).expanduser().resolve()
        self._key_store = key_store or MacOSKeychainKeyStore()
        self._info = StorageInfo(StorageStatus.UNINITIALIZED)
        self._key: bytes | None = None
        self._payload: bytes | None = None

    @property
    def info(self) -> StorageInfo:
        return self._info

    def open(self, *, create: bool) -> StorageInfo:
        self.close()
        if not self._path.exists():
            if not create:
                self._info = StorageInfo(StorageStatus.UNINITIALIZED)
                return self._info
            store_id = str(uuid4())
            key = AESGCM.generate_key(bit_length=256)
            key_created = False
            try:
                self._key_store.set(store_id, key)
                key_created = True
                self._key = key
                self._payload = b'{"records":[]}'
                self._info = StorageInfo(StorageStatus.READY, store_id, created=True)
                self.save_payload(self._payload)
                return self._info
            except Exception as error:
                if key_created:
                    try:
                        self._key_store.delete(store_id)
                    except Exception:
                        pass
                self._clear_memory()
                self._info = StorageInfo(StorageStatus.PROTECTED, store_id, str(error))
                return self._info

        try:
            document = _read_document(self._path)
            store_id = _validate_header(document)
            key = self._key_store.get(store_id)
            if key is None:
                raise StorageProtectedError("The Keychain data key is unavailable.")
            _validate_key(key)
            self._key = key
            self._payload = _decrypt_document(document, key)
            self._info = StorageInfo(StorageStatus.READY, store_id)
        except Exception as error:
            self._clear_memory()
            self._info = StorageInfo(StorageStatus.PROTECTED, reason=str(error))
        return self._info

    def load_payload(self) -> bytes:
        self._require_ready()
        assert self._payload is not None
        return self._payload

    def save_payload(self, payload: bytes) -> None:
        self._require_ready()
        assert self._key is not None and self._info.store_id is not None
        document = _encrypt_document(self._info.store_id, self._key, payload)
        _atomic_write_json(self._path, document)
        self._payload = payload

    def close(self) -> None:
        self._clear_memory()
        if self._info.status is not StorageStatus.UNINITIALIZED:
            self._info = StorageInfo(StorageStatus.CLOSED, self._info.store_id)

    def _require_ready(self) -> None:
        if self._info.status is StorageStatus.PROTECTED:
            raise StorageProtectedError(self._info.reason or "Storage is in protected mode.")
        if self._info.status is not StorageStatus.READY:
            raise StorageError(f"Storage is not ready: {self._info.status.value}")

    def _clear_memory(self) -> None:
        self._key = None
        self._payload = None


def default_store_path() -> Path:
    """Return the generic production location without creating it."""
    return Path.home() / "Library" / "Application Support" / "ALL-is-One" / "stores" / "default.allis"


def _encrypt_document(store_id: str, key: bytes, payload: bytes) -> dict[str, object]:
    nonce = os.urandom(12)
    header = {
        "magic": MacOSEncryptedStoreBackend._MAGIC,
        "format_version": MacOSEncryptedStoreBackend._FORMAT_VERSION,
        "store_id": store_id,
    }
    ciphertext = AESGCM(key).encrypt(nonce, payload, _aad(header))
    return {
        **header,
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
    }


def _decrypt_document(document: dict[str, object], key: bytes) -> bytes:
    header = {
        "magic": document["magic"],
        "format_version": document["format_version"],
        "store_id": document["store_id"],
    }
    try:
        nonce = base64.b64decode(str(document["nonce"]), validate=True)
        ciphertext = base64.b64decode(str(document["ciphertext"]), validate=True)
        if len(nonce) != 12:
            raise ValueError("The encrypted store nonce has an invalid length.")
        return AESGCM(key).decrypt(nonce, ciphertext, _aad(header))
    except (InvalidTag, ValueError, KeyError) as error:
        raise StorageProtectedError("The encrypted store integrity check failed.") from error


def _read_document(path: Path) -> dict[str, object]:
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise StorageProtectedError("The encrypted store cannot be read.") from error
    if not isinstance(document, dict):
        raise StorageProtectedError("The encrypted store document is invalid.")
    return document


def _validate_header(document: dict[str, object]) -> str:
    if document.get("magic") != MacOSEncryptedStoreBackend._MAGIC:
        raise StorageProtectedError("The encrypted store identifier is unknown.")
    if document.get("format_version") != MacOSEncryptedStoreBackend._FORMAT_VERSION:
        raise StorageProtectedError("The encrypted store version is unsupported.")
    store_id = document.get("store_id")
    if not isinstance(store_id, str) or not store_id.strip():
        raise StorageProtectedError("The encrypted store identifier is invalid.")
    if not isinstance(document.get("nonce"), str) or not isinstance(document.get("ciphertext"), str):
        raise StorageProtectedError("The encrypted store payload is incomplete.")
    return store_id


def _aad(header: dict[str, object]) -> bytes:
    return json.dumps(header, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _atomic_write_json(path: Path, document: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(document, sort_keys=True, separators=(",", ":")).encode("utf-8")
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary_path = Path(temporary_name)
    try:
        os.fchmod(descriptor, 0o600)
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_path, path)
        directory_descriptor = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_descriptor)
        finally:
            os.close(directory_descriptor)
    except Exception:
        try:
            os.close(descriptor)
        except OSError:
            pass
        raise
    finally:
        temporary_path.unlink(missing_ok=True)


def _validate_key(key: bytes) -> None:
    if len(key) != 32:
        raise ValueError("The macOS encrypted store requires a 256-bit data key.")
