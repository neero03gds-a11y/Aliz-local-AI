"""Lifecycle coordinator for the ALL-is-One runtime."""

from __future__ import annotations

import logging
import platform
from enum import StrEnum
from pathlib import Path
from threading import Event, RLock

from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Platform.adapter import PlatformAdapter


class EngineState(StrEnum):
    CREATED = "created"
    STARTING = "starting"
    READY = "ready"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"


class Engine:
    """Build, run and stop the platform runtime without Core logic."""

    def __init__(self, config: EngineConfig, application_root: str | Path | None = None) -> None:
        self._config = config
        self._application_root = Path(application_root or Path.cwd()).expanduser().resolve()
        self._state = EngineState.CREATED
        self._runtime: EngineRuntime | None = None
        self._platform: PlatformAdapter | None = None
        self._shutdown_requested = Event()
        self._lock = RLock()
        self._logger = logging.getLogger("all_is_one.engine")

    @property
    def state(self) -> EngineState:
        return self._state

    @property
    def runtime(self) -> EngineRuntime:
        if self._runtime is None:
            raise RuntimeError("Engine runtime is available only in READY state.")
        return self._runtime

    def start(self) -> EngineRuntime:
        """Build the runtime and transition atomically to ``READY``."""
        with self._lock:
            if self._state is EngineState.READY:
                return self.runtime
            if self._state not in (EngineState.CREATED, EngineState.STOPPED):
                raise RuntimeError(f"Cannot start Engine from state: {self._state.value}")
            self._state = EngineState.STARTING
            self._shutdown_requested.clear()
            self._configure_logging()
            platform_adapter: PlatformAdapter | None = None
            try:
                platform_adapter = self._create_platform()
                discovery_snapshot = platform_adapter.discover()
                platform_adapter.start_monitor()
                self._platform = platform_adapter
                self._runtime = EngineRuntime(
                    config=self._config,
                    platform=platform_adapter,
                    discovery_snapshot=discovery_snapshot,
                )
                self._state = EngineState.READY
                self._logger.info("ALL-is-One Engine is ready.")
                return self._runtime
            except Exception:
                if platform_adapter is not None:
                    try:
                        platform_adapter.stop_monitor()
                    except Exception:
                        self._logger.exception("Platform rollback failed.")
                self._platform = None
                self._runtime = None
                self._state = EngineState.FAILED
                self._logger.exception("ALL-is-One Engine startup failed.")
                raise

    def run(self) -> EngineRuntime:
        """Run until ``request_shutdown`` is called, then stop cleanly."""
        runtime = self.start()
        self.wait_for_shutdown()
        self.stop()
        return runtime

    def wait_for_shutdown(self) -> None:
        """Block while the Engine is ready, without changing lifecycle state."""
        if self._state is not EngineState.READY:
            raise RuntimeError("Engine can wait for shutdown only in READY state.")
        self._shutdown_requested.wait()

    def request_shutdown(self) -> None:
        """Request a graceful shutdown from a signal handler or caller."""
        self._shutdown_requested.set()

    def stop(self) -> None:
        """Stop the Platform and transition to ``STOPPED``."""
        with self._lock:
            if self._state is EngineState.STOPPED:
                return
            if self._state is EngineState.CREATED:
                self._state = EngineState.STOPPED
                return
            self._state = EngineState.STOPPING
            platform_adapter = self._platform
            self._platform = None
            self._runtime = None
            try:
                if platform_adapter is not None:
                    platform_adapter.stop_monitor()
            finally:
                self._state = EngineState.STOPPED
                self._logger.info("ALL-is-One Engine stopped.")

    def restart(self) -> EngineRuntime:
        """Perform an explicit, caller-requested restart without retry policy."""
        self.stop()
        return self.start()

    def _create_platform(self) -> PlatformAdapter:
        system = platform.system()
        if system == "Darwin":
            # kqueue is macOS-only; importing this module on Windows would make
            # the otherwise platform-neutral Engine fail during module import.
            from Platform.macOS.adapter import MacOSAdapter

            return MacOSAdapter(filesystem_watch_paths=self._config.filesystem_watch_paths)
        if system == "Windows":
            # Windows-only dependencies (for example ``psutil``) must not be
            # imported while the macOS Developer Alpha is starting.
            from Platform.Windows.adapter import WindowsAdapter

            return WindowsAdapter(filesystem_watch_paths=self._config.filesystem_watch_paths)
        if system == "Linux":
            # Linux-native modules stay behind the Engine boundary so Core
            # remains independent from inotify, D-Bus and desktop APIs.
            from Platform.Linux.adapter import LinuxAdapter

            return LinuxAdapter()
        raise RuntimeError(f"Unsupported operating system: {system}")

    def _configure_logging(self) -> None:
        logging_root = logging.getLogger("all_is_one")
        logging_root.setLevel(self._config.log_level)
        logging_root.propagate = False
        for handler in tuple(logging_root.handlers):
            logging_root.removeHandler(handler)
            handler.close()

        formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logging_root.addHandler(console_handler)

        if self._config.log_file is not None:
            self._config.log_file.parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(self._config.log_file, encoding="utf-8")
            file_handler.setFormatter(formatter)
            logging_root.addHandler(file_handler)
