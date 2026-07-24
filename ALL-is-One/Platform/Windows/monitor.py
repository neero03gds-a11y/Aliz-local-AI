"""Read-only Windows filesystem monitor using ReadDirectoryChangesW."""

from __future__ import annotations

import ctypes
import platform
from collections.abc import Callable, Iterable
from pathlib import Path
from threading import Event, RLock, Thread

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class WindowsFilesystemMonitor(PlatformMonitor):
    """Translate native directory notifications for explicitly chosen paths."""

    _FILE_LIST_DIRECTORY = 0x0001
    _FILE_SHARE_READ = 0x00000001
    _FILE_SHARE_WRITE = 0x00000002
    _FILE_SHARE_DELETE = 0x00000004
    _OPEN_EXISTING = 3
    _FILE_FLAG_BACKUP_SEMANTICS = 0x02000000
    _INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value
    _NOTIFY_FILTER = 0x00000001 | 0x00000002 | 0x00000004 | 0x00000008 | 0x00000010
    _ACTIONS = {
        1: "filesystem.created",
        2: "filesystem.deleted",
        3: "filesystem.modified",
        4: "filesystem.renamed_from",
        5: "filesystem.renamed_to",
    }

    def __init__(self, watch_paths: Iterable[str | Path] = ()) -> None:
        resolved_paths = tuple(Path(path).expanduser().resolve() for path in watch_paths)
        if len(set(resolved_paths)) != len(resolved_paths):
            raise ValueError("Filesystem watch paths must be unique.")
        self._watch_paths = resolved_paths
        self._events = EventBus()
        self._lock = RLock()
        self._stop_requested = Event()
        self._threads: list[Thread] = []
        self._handles: list[int] = []
        self._running = False

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Windows":
            raise RuntimeError("WindowsFilesystemMonitor can run only on Windows.")
        with self._lock:
            if self._running:
                return
            self._stop_requested.clear()
            self._handles = []
            self._threads = []
            try:
                for watch_path in self._watch_paths:
                    if not watch_path.is_dir():
                        raise ValueError(f"Filesystem watch path is not a directory: {watch_path}")
                    handle = self._open_directory(watch_path)
                    self._handles.append(handle)
                    thread = Thread(
                        target=self._watch,
                        args=(watch_path, handle),
                        name=f"ALL-is Windows filesystem monitor: {watch_path}",
                        daemon=True,
                    )
                    thread.start()
                    self._threads.append(thread)
                self._running = True
            except Exception:
                self._stop_requested.set()
                self._close_handles()
                self._threads = []
                self._running = False
                raise

    def stop(self) -> None:
        with self._lock:
            if not self._running:
                return
            self._stop_requested.set()
            self._close_handles()
            threads = tuple(self._threads)
            self._threads = []
            self._running = False
        for thread in threads:
            thread.join(timeout=2)

    def _watch(self, root: Path, handle: int) -> None:
        buffer = ctypes.create_string_buffer(64 * 1024)
        bytes_returned = ctypes.c_ulong()
        while not self._stop_requested.is_set():
            success = ctypes.windll.kernel32.ReadDirectoryChangesW(
                ctypes.c_void_p(handle), buffer, len(buffer), True, self._NOTIFY_FILTER,
                ctypes.byref(bytes_returned), None, None,
            )
            if not success:
                return
            self._publish_notifications(root, buffer.raw[:bytes_returned.value])

    def _publish_notifications(self, root: Path, data: bytes) -> None:
        offset = 0
        while offset < len(data):
            next_offset = int.from_bytes(data[offset:offset + 4], "little")
            action = int.from_bytes(data[offset + 4:offset + 8], "little")
            name_size = int.from_bytes(data[offset + 8:offset + 12], "little")
            name = data[offset + 12:offset + 12 + name_size].decode("utf-16-le", errors="replace")
            event_type = self._ACTIONS.get(action, "filesystem.changed")
            self._events.publish(PlatformEvent(
                source="windows.ReadDirectoryChangesW",
                category=EventCategory.FILE,
                type=event_type,
                payload={"path": str(root / name), "root": str(root)},
                metadata={"scope": "read_only", "origin": "ReadDirectoryChangesW"},
            ))
            if next_offset == 0:
                return
            offset += next_offset

    @classmethod
    def _open_directory(cls, path: Path) -> int:
        handle = ctypes.windll.kernel32.CreateFileW(
            str(path), cls._FILE_LIST_DIRECTORY,
            cls._FILE_SHARE_READ | cls._FILE_SHARE_WRITE | cls._FILE_SHARE_DELETE,
            None, cls._OPEN_EXISTING, cls._FILE_FLAG_BACKUP_SEMANTICS, None,
        )
        if handle == cls._INVALID_HANDLE_VALUE:
            raise OSError(ctypes.get_last_error(), f"Could not watch directory: {path}")
        return int(handle)

    def _close_handles(self) -> None:
        for handle in self._handles:
            ctypes.windll.kernel32.CloseHandle(ctypes.c_void_p(handle))
        self._handles = []
