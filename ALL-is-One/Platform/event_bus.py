"""Platform-independent in-process event bus."""

from __future__ import annotations

from collections.abc import Callable
from threading import RLock

from Platform.event import PlatformEvent

EventHandler = Callable[[PlatformEvent], None]


class EventBus:
    """Publish only ``PlatformEvent`` objects; no platform details leak to Core."""

    def __init__(self) -> None:
        self._handlers: set[EventHandler] = set()
        self._lock = RLock()

    def subscribe(self, handler: EventHandler) -> Callable[[], None]:
        """Register a handler and return a function that removes it."""
        with self._lock:
            self._handlers.add(handler)

        def unsubscribe() -> None:
            with self._lock:
                self._handlers.discard(handler)

        return unsubscribe

    def publish(self, event: PlatformEvent) -> None:
        """Deliver an event without allowing one listener to stop the others."""
        with self._lock:
            handlers = tuple(self._handlers)
        for handler in handlers:
            try:
                handler(event)
            except Exception:
                # A Core listener may fail; the native event stream must remain alive.
                continue
