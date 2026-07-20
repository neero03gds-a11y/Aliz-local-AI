"""macOS filesystem monitor using the native kqueue API directly.

No polling loop and no third-party monitoring dependency is used.  The monitor
blocks while macOS has no events and wakes only for a watched directory change
or a request to stop.
"""

from __future__ import annotations

import os
import select
from collections.abc import Callable, Iterable
from pathlib import Path
from threading import Event, RLock, Thread
from typing import Any

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class MacOSMonitor(PlatformMonitor):
    """Report filesystem changes for explicitly configured directory trees."""

    _VNODE_FLAGS = (
        select.KQ_NOTE_DELETE
        | select.KQ_NOTE_WRITE
        | select.KQ_NOTE_EXTEND
        | select.KQ_NOTE_ATTRIB
        | select.KQ_NOTE_LINK
        | select.KQ_NOTE_RENAME
        | select.KQ_NOTE_REVOKE
    )

    def __init__(self, watch_paths: Iterable[str | Path] = ()) -> None:
        self._watch_paths = tuple(Path(path).expanduser().resolve() for path in watch_paths)
        self._events = EventBus()
        self._lock = RLock()
        self._thread: Thread | None = None
        self._stop_signal = Event()
        self._ready_signal = Event()
        self._startup_error: Exception | None = None
        self._control_read: int | None = None
        self._control_write: int | None = None

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def start(self) -> None:
        """Start a blocking native event stream for the configured paths."""
        with self._lock:
            if self.is_running() or not self._watch_paths:
                return
            self._stop_signal.clear()
            self._ready_signal.clear()
            self._startup_error = None
            self._control_read, self._control_write = os.pipe()
            self._thread = Thread(target=self._run, name="ALL-is macOS Monitor", daemon=True)
            self._thread.start()
        if not self._ready_signal.wait(timeout=5):
            self.stop()
            raise RuntimeError("The macOS monitor did not become ready.")
        if self._startup_error is not None:
            raise RuntimeError("The macOS monitor could not start.") from self._startup_error

    def stop(self) -> None:
        """Wake the blocked event stream and wait for clean shutdown."""
        with self._lock:
            thread = self._thread
            control_write = self._control_write
            self._stop_signal.set()
            if control_write is not None:
                try:
                    os.write(control_write, b"x")
                except OSError:
                    pass
        if thread is not None:
            thread.join()

    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def _run(self) -> None:
        descriptors: dict[int, Path] = {}
        queue = select.kqueue()
        try:
            self._register_control(queue)
            descriptors = self._register_directories(queue)
            self._ready_signal.set()
            while not self._stop_signal.is_set():
                events = queue.control([], 64, None)
                for event in events:
                    if event.ident == self._control_read:
                        return
                    path = descriptors.get(event.ident)
                    if path is not None:
                        self._publish_filesystem_event(path, event.fflags)
        except Exception as error:
            self._startup_error = error
            self._ready_signal.set()
        finally:
            self._ready_signal.set()
            queue.close()
            for descriptor in descriptors:
                os.close(descriptor)
            self._close_control_pipe()
            with self._lock:
                self._thread = None

    def _register_control(self, queue: select.kqueue) -> None:
        assert self._control_read is not None
        queue.control(
            [select.kevent(self._control_read, filter=select.KQ_FILTER_READ, flags=select.KQ_EV_ADD)],
            0,
            0,
        )

    def _register_directories(self, queue: select.kqueue) -> dict[int, Path]:
        descriptors: dict[int, Path] = {}
        for root in self._watch_paths:
            if not root.is_dir():
                continue
            for directory, _, _ in os.walk(root):
                path = Path(directory)
                try:
                    descriptor = os.open(path, os.O_EVTONLY)
                    queue.control(
                        [
                            select.kevent(
                                descriptor,
                                filter=select.KQ_FILTER_VNODE,
                                flags=select.KQ_EV_ADD | select.KQ_EV_ENABLE | select.KQ_EV_CLEAR,
                                fflags=self._VNODE_FLAGS,
                            )
                        ],
                        0,
                        0,
                    )
                except OSError:
                    continue
                descriptors[descriptor] = path
        return descriptors

    def _publish_filesystem_event(self, path: Path, flags: int) -> None:
        changes = [
            name
            for name, flag in {
                "deleted": select.KQ_NOTE_DELETE,
                "modified": select.KQ_NOTE_WRITE,
                "extended": select.KQ_NOTE_EXTEND,
                "metadata_changed": select.KQ_NOTE_ATTRIB,
                "link_changed": select.KQ_NOTE_LINK,
                "renamed": select.KQ_NOTE_RENAME,
                "revoked": select.KQ_NOTE_REVOKE,
            }.items()
            if flags & flag
        ]
        self._events.publish(
            PlatformEvent(
                source="macOS.kqueue",
                category=EventCategory.FILE,
                type="filesystem.directory_changed",
                payload={"path": str(path), "changes": changes},
                metadata={"watcher": "kqueue", "recursive": True},
            )
        )

    def _close_control_pipe(self) -> None:
        with self._lock:
            descriptors = (self._control_read, self._control_write)
            self._control_read = None
            self._control_write = None
        for descriptor in descriptors:
            if descriptor is not None:
                try:
                    os.close(descriptor)
                except OSError:
                    pass
