"""Event-driven monitor for locally stored Ollama model manifests."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from Platform.event import EventCategory, PlatformEvent
from Platform.event_bus import EventBus
from Platform.macOS.monitor import MacOSMonitor
from Platform.monitor import PlatformMonitor


class MacOSAIModelMonitor(PlatformMonitor):
    """Publish local AI-model inventory changes through native kqueue events.

    The first implementation observes Ollama's local manifest store.  It
    contains no model selection, prompt, inference or provider decision logic.
    The provider name remains event data so other AI service monitors can use
    the same platform-neutral event contract later.
    """

    def __init__(
        self,
        manifest_root: str | Path | None = None,
        provider: str = "ollama",
    ) -> None:
        self._provider = provider
        self._manifest_root = Path(
            manifest_root or Path.home() / ".ollama" / "models" / "manifests"
        ).expanduser().resolve()
        self._events = EventBus()
        self._watcher = MacOSMonitor([self._manifest_root])
        self._unsubscribe_watcher = self._watcher.subscribe(self._handle_store_change)
        self._models: frozenset[str] = frozenset()

    def subscribe(self, handler: Callable[[PlatformEvent], None]) -> Callable[[], None]:
        return self._events.subscribe(handler)

    def start(self) -> None:
        """Record the initial inventory and subscribe to native store events."""
        self._models = self._discover_models()
        self._watcher.start()

    def stop(self) -> None:
        self._watcher.stop()

    def is_running(self) -> bool:
        return self._watcher.is_running()

    def _handle_store_change(self, _event: PlatformEvent) -> None:
        current_models = self._discover_models()
        added_models = sorted(current_models - self._models)
        removed_models = sorted(self._models - current_models)
        if not added_models and not removed_models:
            return
        self._models = current_models
        self._events.publish(
            PlatformEvent(
                source="macOS.Ollama.ModelStore",
                category=EventCategory.AI,
                type="ai.models_changed",
                payload={
                    "provider": self._provider,
                    "added_models": added_models,
                    "removed_models": removed_models,
                    "models": sorted(current_models),
                },
                metadata={
                    "scope": "local_model_inventory",
                    "origin": "kqueue",
                    "model_store": str(self._manifest_root),
                },
            )
        )

    def _discover_models(self) -> frozenset[str]:
        if not self._manifest_root.is_dir():
            return frozenset()
        models = {
            self._model_name(path)
            for path in self._manifest_root.rglob("*")
            if path.is_file()
        }
        return frozenset(model for model in models if model is not None)

    def _model_name(self, path: Path) -> str | None:
        try:
            parts = path.relative_to(self._manifest_root).parts
        except ValueError:
            return None
        if len(parts) < 3:
            return None

        namespace = parts[1:-1]
        if namespace[0] == "library":
            namespace = namespace[1:]
        if not namespace:
            return None
        return f"{'/'.join(namespace)}:{parts[-1]}"
