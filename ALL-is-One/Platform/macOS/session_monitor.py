"""Read-only macOS screen-lock session signal monitor."""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path
from threading import Event, RLock, Thread
from typing import Any, TextIO

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class MacOSSessionMonitor(PlatformMonitor):
    """Translate macOS lock/unlock notifications without reading credentials."""

    def __init__(self, swift_binary: str | None = None) -> None:
        self._swift_binary = swift_binary or shutil.which("swift")
        self._events = EventBus()
        self._lock = RLock()
        self._ready = Event()
        self._process: subprocess.Popen[str] | None = None
        self._reader: Thread | None = None
        self._startup_error: Exception | None = None

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        return self._process is not None and self._process.poll() is None

    def start(self) -> None:
        with self._lock:
            if self.is_running():
                return
            if platform.system() != "Darwin":
                raise RuntimeError("MacOSSessionMonitor can run only on macOS.")
            if self._swift_binary is None:
                raise RuntimeError("Swift is required for the native session monitor.")
            self._ready.clear(); self._startup_error = None
            self._process = subprocess.Popen(
                [self._swift_binary, str(self._helper_path())], stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1,
            )
            self._reader = Thread(target=self._read_events, name="ALL-is macOS Session Monitor", daemon=True)
            self._reader.start()
        if not self._ready.wait(timeout=15):
            self.stop(); raise RuntimeError("The macOS session monitor did not become ready.")
        if self._startup_error is not None:
            raise RuntimeError("The macOS session monitor could not start.") from self._startup_error

    def stop(self) -> None:
        with self._lock:
            process, reader = self._process, self._reader
            self._process = None; self._reader = None
        if process is not None and process.poll() is None:
            process.terminate()
        if reader is not None:
            reader.join(timeout=5)
        if process is not None and process.poll() is None:
            process.kill(); process.wait(timeout=5)

    @staticmethod
    def _helper_path() -> Path:
        return Path(__file__).with_name("session_monitor.swift")

    def _read_events(self) -> None:
        process = self._process
        if process is None or process.stdout is None:
            self._startup_error = RuntimeError("The native session monitor has no event stream."); self._ready.set(); return
        try:
            for line in process.stdout:
                message = json.loads(line)
                if message.get("kind") == "ready": self._ready.set(); continue
                self._publish_message(message)
        except Exception as error:
            self._startup_error = error; self._ready.set()
        finally:
            if not self._ready.is_set():
                self._startup_error = RuntimeError("The native session monitor stopped before becoming ready."); self._ready.set()

    def _publish_message(self, message: dict[str, Any]) -> None:
        event_type = {"locked": "session.locked", "unlocked": "session.unlocked"}.get(message.get("kind"))
        if event_type is None:
            return
        self._events.publish(PlatformEvent(
            source="macOS.DistributedNotificationCenter", category=EventCategory.SESSION,
            type=event_type, metadata={"scope": "read_only", "monitor": "session"},
        ))
