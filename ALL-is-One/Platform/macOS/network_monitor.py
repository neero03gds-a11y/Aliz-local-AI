"""Read-only monitor for macOS network path changes."""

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


class MacOSNetworkMonitor(PlatformMonitor):
    """Publish native Network framework path-state changes.

    This monitor reports path availability and interface characteristics. It
    does not inspect packet contents, network traffic or remote destinations.
    """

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

    def start(self) -> None:
        with self._lock:
            if self.is_running():
                return
            if platform.system() != "Darwin":
                raise RuntimeError("MacOSNetworkMonitor can run only on macOS.")
            if self._swift_binary is None:
                raise RuntimeError("Swift is required for the native Network framework monitor.")
            self._ready.clear()
            self._startup_error = None
            self._process = subprocess.Popen(
                [self._swift_binary, str(self._helper_path())],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            self._reader = Thread(target=self._read_events, name="ALL-is macOS Network Monitor", daemon=True)
            self._reader.start()

        if not self._ready.wait(timeout=15):
            self.stop()
            raise RuntimeError("The macOS network monitor did not become ready.")
        if self._startup_error is not None:
            raise RuntimeError("The macOS network monitor could not start.") from self._startup_error

    def stop(self) -> None:
        with self._lock:
            process = self._process
            reader = self._reader
            self._process = None
            self._reader = None
        if process is not None and process.poll() is None:
            process.terminate()
        if reader is not None:
            reader.join(timeout=5)
        if process is not None and process.poll() is None:
            process.kill()
            process.wait(timeout=5)

    def is_running(self) -> bool:
        return self._process is not None and self._process.poll() is None

    @staticmethod
    def _helper_path() -> Path:
        return Path(__file__).with_name("network_monitor.swift")

    def _read_events(self) -> None:
        process = self._process
        if process is None or process.stdout is None:
            self._startup_error = RuntimeError("The native network monitor has no event stream.")
            self._ready.set()
            return
        try:
            self._read_stream(process.stdout)
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if not self._ready.is_set():
                self._startup_error = RuntimeError("The native network monitor stopped before becoming ready.")
                self._ready.set()

    def _read_stream(self, stream: TextIO) -> None:
        for line in stream:
            message = json.loads(line)
            if message.get("kind") == "ready":
                self._ready.set()
                continue
            self._publish_message(message)

    def _publish_message(self, message: dict[str, Any]) -> None:
        if message.get("kind") != "path_changed":
            return
        self._events.publish(
            PlatformEvent(
                source="macOS.Network.NWPathMonitor",
                category=EventCategory.NETWORK,
                type="network.path_changed",
                payload=message.get("path", {}),
                metadata={"scope": "network_path", "origin": "NWPathMonitor"},
            )
        )
