"""Read-only monitor for locally stored Ollama model manifests on Windows."""

from __future__ import annotations

import platform
from collections.abc import Callable
from pathlib import Path
from threading import Event, RLock, Thread

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.monitor import PlatformMonitor


class WindowsAIModelMonitor(PlatformMonitor):
    """Publish local Ollama inventory changes without model execution or I/O writes."""

    def __init__(self, manifest_root: str | Path | None = None, provider: str = "ollama", interval_seconds: float = 2.0) -> None:
        self._manifest_root = Path(
            manifest_root or Path.home() / ".ollama" / "models" / "manifests"
        ).expanduser().resolve()
        self._provider = provider
        self._interval_seconds = interval_seconds
        self._events = EventBus()
        self._lock = RLock()
        self._stop_requested = Event()
        self._thread: Thread | None = None
        self._running = False
        self._models: frozenset[str] = frozenset()

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        if platform.system() != "Windows":
            raise RuntimeError("WindowsAIModelMonitor can run only on Windows.")
        with self._lock:
            if self._running:
                return
            self._models = self._discover_models()
            self._stop_requested.clear()
            self._thread = Thread(target=self._run, name="ALL-is Windows AI model monitor", daemon=True)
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
            raise RuntimeError("The Windows AI model monitor did not stop cleanly.")
        with self._lock:
            self._thread = None
            self._running = False

    def _run(self) -> None:
        try:
            while not self._stop_requested.wait(self._interval_seconds):
                self._handle_store_change()
        finally:
            with self._lock:
                self._running = False

    def _handle_store_change(self) -> None:
        current_models = self._discover_models()
        added_models = sorted(current_models - self._models)
        removed_models = sorted(self._models - current_models)
        if not added_models and not removed_models:
            return
        self._models = current_models
        self._events.publish(PlatformEvent(
            source="windows.Ollama.ModelStore", category=EventCategory.AI,
            type="ai.models_changed",
            payload={"provider": self._provider, "added_models": added_models,
                     "removed_models": removed_models, "models": sorted(current_models)},
            metadata={"scope": "local_model_inventory", "origin": "manifest_scan",
                      "model_store": str(self._manifest_root)},
        ))

    def _discover_models(self) -> frozenset[str]:
        if not self._manifest_root.is_dir():
            return frozenset()
        models = {self._model_name(path) for path in self._manifest_root.rglob("*") if path.is_file()}
        return frozenset(model for model in models if model is not None)

    def _model_name(self, path: Path) -> str | None:
        try:
            parts = path.relative_to(self._manifest_root).parts
        except ValueError:
            return None
        if len(parts) < 3:
            return None
        namespace = parts[1:-1]
        if namespace and namespace[0] == "library":
            namespace = namespace[1:]
        return f"{'/'.join(namespace)}:{parts[-1]}" if namespace else None
