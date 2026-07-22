"""Initial constitution-aligned Core lifecycle and event reception."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from threading import RLock

from Core.Identity.Constitution.IdentityConstitution import ConstitutionReference
from Core.capability_registry import CapabilityRegistry
from Core.runtime import CoreRuntime
from Engine.runtime import EngineRuntime
from Platform.event import PlatformEvent


class CoreState(StrEnum):
    CREATED = "created"
    STARTING = "starting"
    READY = "ready"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class CoreTelemetry:
    """Ephemeral, non-persistent Core event reception state."""

    received_event_count: int
    last_event: PlatformEvent | None


class Core:
    """Receive platform state and events without deciding or acting on them."""

    def __init__(self, constitution_path: str | Path | None = None) -> None:
        self._constitution_path = Path(constitution_path or self._default_constitution_path())
        self._state = CoreState.CREATED
        self._runtime: CoreRuntime | None = None
        self._unsubscribe = None
        self._received_event_count = 0
        self._last_event: PlatformEvent | None = None
        self._lock = RLock()
        self._logger = logging.getLogger("all_is_one.core")

    @property
    def state(self) -> CoreState:
        return self._state

    @property
    def runtime(self) -> CoreRuntime:
        if self._runtime is None:
            raise RuntimeError("Core runtime is available only in READY state.")
        return self._runtime

    @property
    def telemetry(self) -> CoreTelemetry:
        return CoreTelemetry(self._received_event_count, self._last_event)

    def start(self, engine_runtime: EngineRuntime) -> CoreRuntime:
        """Build CoreRuntime and subscribe to platform-neutral events."""
        with self._lock:
            if self._state is CoreState.READY:
                return self.runtime
            if self._state not in (CoreState.CREATED, CoreState.STOPPED):
                raise RuntimeError(f"Cannot start Core from state: {self._state.value}")
            self._state = CoreState.STARTING
            self._received_event_count = 0
            self._last_event = None
            unsubscribe = None
            try:
                constitution = ConstitutionReference.load(self._constitution_path)
                capabilities = CapabilityRegistry.from_discovery(engine_runtime.discovery_snapshot)
                unsubscribe = engine_runtime.subscribe_events(self._receive_event)
                self._runtime = CoreRuntime(engine_runtime, constitution, capabilities)
                self._unsubscribe = unsubscribe
                self._state = CoreState.READY
                self._logger.info("ALL-is-One Core is ready with Constitution v%s.", constitution.version)
                return self._runtime
            except Exception:
                if unsubscribe is not None:
                    unsubscribe()
                self._runtime = None
                self._unsubscribe = None
                self._state = CoreState.FAILED
                self._logger.exception("ALL-is-One Core startup failed.")
                raise

    def stop(self) -> None:
        """Remove the event subscription and release runtime references."""
        with self._lock:
            if self._state is CoreState.STOPPED:
                return
            if self._state is CoreState.CREATED:
                self._state = CoreState.STOPPED
                return
            self._state = CoreState.STOPPING
            unsubscribe = self._unsubscribe
            self._unsubscribe = None
            self._runtime = None
            try:
                if unsubscribe is not None:
                    unsubscribe()
            finally:
                self._state = CoreState.STOPPED
                self._logger.info("ALL-is-One Core stopped.")

    def _receive_event(self, event: PlatformEvent) -> None:
        """Record receipt transparently; interpretation belongs to later work."""
        with self._lock:
            if self._state is not CoreState.READY:
                return
            self._received_event_count += 1
            self._last_event = event
        self._logger.info("Platform event received: %s from %s.", event.type, event.source)

    @staticmethod
    def _default_constitution_path() -> Path:
        return Path(__file__).resolve().parents[2] / "Docs" / "Constitution" / "ALL_IS_ONE_ALKOTMANY.md"
