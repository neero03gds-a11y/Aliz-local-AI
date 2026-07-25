"""Read-only monitor for supported Windows service lifecycle changes."""

from __future__ import annotations

import platform
from collections.abc import Callable
from threading import Event, RLock, Thread
from typing import Any

import psutil

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class WindowsServiceMonitor(PlatformMonitor):
    """Observe the local Ollama service application without controlling it."""

    def __init__(self, service_name: str = "Ollama", process_name: str = "ollama.exe", interval_seconds: float = 2.0) -> None:
        self._service_name = service_name
        self._process_name = process_name.casefold()
        self._interval_seconds = interval_seconds
        self._events = EventBus()
        self._lock = RLock()
        self._stop_requested = Event()
        self._thread: Thread | None = None
        self._running = False
        self._was_running: bool | None = None

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Windows":
            raise RuntimeError("WindowsServiceMonitor can run only on Windows.")
        with self._lock:
            if self._running:
                return
            self._stop_requested.clear()
            self._was_running = bool(self._running_pids())
            self._thread = Thread(target=self._run, name="ALL-is Windows service monitor", daemon=True)
            self._running = True
            self._thread.start()

    def stop(self) -> None:
        with self._lock:
            thread = self._thread
            if thread is None:
                return
            self._stop_requested.set()
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("The Windows service monitor did not stop cleanly.")
        with self._lock:
            self._thread = None
            self._running = False
            self._was_running = None

    def _run(self) -> None:
        try:
            while not self._stop_requested.wait(self._interval_seconds):
                pids = self._running_pids()
                running = bool(pids)
                if self._was_running is False and running:
                    self._publish_message("service_application_launched", pids)
                elif self._was_running is True and not running:
                    self._publish_message("service_application_terminated", ())
                self._was_running = running
        finally:
            with self._lock:
                self._running = False

    def _running_pids(self) -> tuple[int, ...]:
        pids: list[int] = []
        for process in psutil.process_iter(("pid", "name")):
            try:
                if (process.info.get("name") or "").casefold() == self._process_name:
                    pids.append(int(process.info["pid"]))
            except (psutil.Error, OSError):
                continue
        return tuple(sorted(pids))

    def _publish_message(self, kind: str, pids: tuple[int, ...] = ()) -> None:
        event_type = {
            "service_application_launched": "service.application_launched",
            "service_application_terminated": "service.application_terminated",
        }[kind]
        self._events.publish(PlatformEvent(
            source="windows.ServiceControlManager", category=EventCategory.SERVICE,
            type=event_type, payload={"name": self._service_name, "pids": list(pids)},
            metadata={"scope": "supported_local_service_application", "origin": "process_inventory"},
        ))
