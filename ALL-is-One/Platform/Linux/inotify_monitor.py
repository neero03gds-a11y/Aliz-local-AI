"""Native inotify-backed Linux state monitors."""

from __future__ import annotations

import ctypes
import os
import platform
import select
import struct
from collections.abc import Callable
from pathlib import Path
from threading import Event, RLock, Thread
from typing import Any

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class LinuxPathSnapshotMonitor(PlatformMonitor):
    """Recompute bounded metadata after native filesystem notifications."""

    _EVENT = struct.Struct("iIII")
    _MASK = 0x00000FFF | 0x00004000 | 0x00008000

    def __init__(self, root: str | Path | tuple[str | Path, ...], snapshot: Callable[[], Any], event_factory: Callable[[Any, Any], PlatformEvent | None]) -> None:
        supplied_roots = root if isinstance(root, tuple) else (root,)
        self._roots = tuple(Path(item).expanduser().resolve() for item in supplied_roots)
        self._snapshot, self._event_factory = snapshot, event_factory
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._thread: Thread | None = None
        self._stop_reader: int | None = None
        self._stop_writer: int | None = None
        self._running = False
        self._startup_error: Exception | None = None

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Linux":
            raise RuntimeError("inotify monitors can run only on Linux.")
        with self._lock:
            if self._running:
                return
            self._ready.clear()
            self._startup_error = None
            self._stop_reader, self._stop_writer = os.pipe2(os.O_NONBLOCK | os.O_CLOEXEC)
            self._thread = Thread(target=self._run, name="ALL-is Linux inotify monitor", daemon=True)
            self._thread.start()
        if not self._ready.wait(timeout=5):
            self.stop()
            raise RuntimeError("The Linux inotify monitor did not become ready.")
        if self._startup_error is not None:
            error = self._startup_error
            self.stop()
            raise RuntimeError("The Linux inotify monitor could not start.") from error

    def stop(self) -> None:
        with self._lock:
            thread, writer = self._thread, self._stop_writer
            if thread is None:
                return
        if writer is not None:
            try:
                os.write(writer, b"x")
            except OSError:
                pass
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Linux inotify monitor did not stop cleanly.")
        with self._lock:
            for descriptor in (self._stop_reader, self._stop_writer):
                if descriptor is not None:
                    os.close(descriptor)
            self._stop_reader = self._stop_writer = None
            self._thread = None
            self._running = False

    def _run(self) -> None:
        descriptor = -1
        try:
            libc = ctypes.CDLL(None, use_errno=True)
            descriptor = libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)
            if descriptor < 0:
                raise OSError(ctypes.get_errno(), "inotify_init1 failed")
            previous = self._snapshot()
            watched: frozenset[Path] = frozenset()
            watch_descriptors: set[int] = set()
            while True:
                watch_roots = self._watch_roots()
                if watch_roots != watched:
                    for watch_descriptor in watch_descriptors:
                        libc.inotify_rm_watch(descriptor, watch_descriptor)
                    watch_descriptors.clear()
                    for watch_root in watch_roots:
                        watch_descriptor = libc.inotify_add_watch(descriptor, os.fsencode(watch_root), self._MASK)
                        if watch_descriptor < 0:
                            raise OSError(ctypes.get_errno(), f"Cannot watch {watch_root}")
                        watch_descriptors.add(watch_descriptor)
                    watched = watch_roots
                with self._lock:
                    self._running = True
                self._ready.set()
                stop_reader = self._stop_reader
                if stop_reader is None:
                    raise RuntimeError("The inotify stop channel is unavailable.")
                readable, _, _ = select.select([descriptor, stop_reader], [], [])
                if stop_reader in readable:
                    break
                if descriptor in readable:
                    os.read(descriptor, 65536)
                    current = self._snapshot()
                    event = self._event_factory(previous, current)
                    previous = current
                    if event is not None:
                        self._events.publish(event)
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if descriptor >= 0:
                os.close(descriptor)
            with self._lock:
                self._running = False
            self._ready.set()

    @staticmethod
    def _closest_existing_root(root: Path) -> Path:
        candidate = root
        while not candidate.is_dir() and candidate != candidate.parent:
            candidate = candidate.parent
        return candidate

    def _watch_roots(self) -> frozenset[Path]:
        watches: set[Path] = set()
        for root in self._roots:
            closest = self._closest_existing_root(root)
            watches.add(closest)
            if closest == root:
                watches.update(path for path in closest.rglob("*") if path.is_dir())
        return frozenset(watches)


def ollama_model_monitor(manifest_root: str | Path | None = None) -> LinuxPathSnapshotMonitor:
    root = Path(manifest_root or Path.home() / ".ollama/models/manifests").expanduser().resolve()
    def snapshot() -> frozenset[str]:
        if not root.is_dir():
            return frozenset()
        models: set[str] = set()
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            parts = path.relative_to(root).parts
            if len(parts) < 3:
                continue
            namespace = parts[1:-1]
            if namespace and namespace[0] == "library":
                namespace = namespace[1:]
            if namespace:
                models.add(f"{'/'.join(namespace)}:{parts[-1]}")
        return frozenset(models)
    def event(previous: frozenset[str], current: frozenset[str]) -> PlatformEvent | None:
        if previous == current:
            return None
        return PlatformEvent(
            source="linux.Ollama.ModelStore", category=EventCategory.AI, type="ai.models_changed",
            payload={"provider": "ollama", "added_models": sorted(current - previous), "removed_models": sorted(previous - current), "models": sorted(current)},
            metadata={"scope": "local_model_inventory", "origin": "inotify", "model_store": str(root)},
        )
    return LinuxPathSnapshotMonitor(root, snapshot, event)


def ollama_service_monitor(runtime_roots: tuple[str | Path, ...] | None = None) -> LinuxPathSnapshotMonitor:
    roots = tuple(Path(path) for path in (runtime_roots or (f"/run/user/{os.getuid()}/systemd/units", "/run/systemd/units")))
    def snapshot() -> bool:
        return any((path / "invocation:ollama.service").exists() for path in roots)
    def event(previous: bool, current: bool) -> PlatformEvent | None:
        if previous == current:
            return None
        return PlatformEvent(
            source="linux.systemd.runtime", category=EventCategory.SERVICE,
            type="service.application_launched" if current else "service.application_terminated",
            payload={"name": "Ollama"},
            metadata={"scope": "supported_ai_service", "origin": "systemd_runtime_inotify"},
        )
    return LinuxPathSnapshotMonitor(roots, snapshot, event)
