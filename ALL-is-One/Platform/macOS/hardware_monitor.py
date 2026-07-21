"""Read-only monitor for macOS power, thermal and sleep/wake state."""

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


class MacOSHardwareMonitor(PlatformMonitor):
    """Publish native, read-only macOS hardware-state events.

    It observes power sources, thermal state and system sleep/wake only. It
    never changes power settings, fan behaviour or other hardware controls.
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
                raise RuntimeError("MacOSHardwareMonitor can run only on macOS.")
            if self._swift_binary is None:
                raise RuntimeError("Swift is required for the native hardware monitor.")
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
            self._reader = Thread(target=self._read_events, name="ALL-is macOS Hardware Monitor", daemon=True)
            self._reader.start()

        if not self._ready.wait(timeout=15):
            self.stop()
            raise RuntimeError("The macOS hardware monitor did not become ready.")
        if self._startup_error is not None:
            raise RuntimeError("The macOS hardware monitor could not start.") from self._startup_error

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
        return Path(__file__).with_name("hardware_monitor.swift")

    def _read_events(self) -> None:
        process = self._process
        if process is None or process.stdout is None:
            self._startup_error = RuntimeError("The native hardware monitor has no event stream.")
            self._ready.set()
            return
        try:
            self._read_stream(process.stdout)
        except Exception as error:
            self._startup_error = error
            self._ready.set()
        finally:
            if not self._ready.is_set():
                self._startup_error = RuntimeError("The native hardware monitor stopped before becoming ready.")
                self._ready.set()

    def _read_stream(self, stream: TextIO) -> None:
        for line in stream:
            message = json.loads(line)
            if message.get("kind") == "ready":
                self._ready.set()
                continue
            self._publish_message(message)

    def _publish_message(self, message: dict[str, Any]) -> None:
        event_details = {
            "power_state_changed": ("hardware.power_state_changed", "macOS.IOKit", "power"),
            "thermal_state_changed": ("hardware.thermal_state_changed", "macOS.ProcessInfo", "thermal"),
            "system_will_sleep": ("hardware.system_will_sleep", "macOS.NSWorkspace", None),
            "system_did_wake": ("hardware.system_did_wake", "macOS.NSWorkspace", None),
        }
        details = event_details.get(message.get("kind"))
        if details is None:
            return
        event_type, source, payload_key = details
        payload = message.get(payload_key, {}) if payload_key is not None else {}
        self._events.publish(
            PlatformEvent(
                source=source,
                category=EventCategory.HARDWARE,
                type=event_type,
                payload=payload,
                metadata={"scope": "read_only", "monitor": "hardware"},
            )
        )
