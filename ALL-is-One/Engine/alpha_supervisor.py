"""Single-instance process supervisor for the macOS Developer Alpha runtime."""

from __future__ import annotations

import fcntl
import json
import os
import signal
import subprocess
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import StrEnum
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import IO, Any, Callable, Sequence


class AlphaSupervisorState(StrEnum):
    STARTING = "starting"
    READY = "ready"
    STOPPING = "stopping"
    STOPPED = "stopped"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class AlphaSupervisorSnapshot:
    schema: str
    state: AlphaSupervisorState
    supervisor_pid: int | None
    runtime_pid: int | None
    started_at: str | None
    updated_at: str
    exit_code: int | None = None
    reason: str | None = None
    build_identity: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class AlphaInstanceLock:
    """Advisory lock whose descriptor remains held for the runtime lifetime."""

    def __init__(self, path: Path) -> None:
        self._path = path
        self._stream: IO[str] | None = None

    def acquire(self) -> bool:
        self._path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        stream = self._path.open("a+", encoding="utf-8")
        try:
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            stream.close()
            return False
        stream.seek(0)
        stream.truncate()
        stream.write(str(os.getpid()))
        stream.flush()
        os.fsync(stream.fileno())
        self._stream = stream
        return True

    def release(self) -> None:
        if self._stream is None:
            return
        try:
            fcntl.flock(self._stream.fileno(), fcntl.LOCK_UN)
        finally:
            self._stream.close()
            self._stream = None


class AlphaProcessSupervisor:
    """Run one child runtime, publish state and forward graceful shutdown."""

    def __init__(
        self,
        command: Sequence[str],
        *,
        working_directory: Path,
        application_support: Path,
        log_directory: Path,
        build_identity: str | None = None,
        popen: Callable[..., subprocess.Popen[str]] = subprocess.Popen,
    ) -> None:
        if not command:
            raise ValueError("Alpha supervisor requires a runtime command.")
        self._command = tuple(command)
        self._working_directory = working_directory.resolve()
        self._application_support = application_support.resolve()
        self._log_directory = log_directory.resolve()
        self._build_identity = build_identity
        self._popen = popen
        self._lock = AlphaInstanceLock(self._application_support / "runtime.lock")
        self._state_path = self._application_support / "runtime-state.json"
        self._child: subprocess.Popen[str] | None = None
        self._started_at: str | None = None

    def run(self) -> int:
        if not self._lock.acquire():
            self._publish(AlphaSupervisorState.FAILED, reason="already_running")
            return 2
        self._application_support.mkdir(mode=0o700, parents=True, exist_ok=True)
        self._log_directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        self._started_at = self._now()
        self._publish(AlphaSupervisorState.STARTING)
        previous_handlers: dict[int, Any] = {}
        log_path = self._log_directory / "resident-runtime.log"
        try:
            with log_path.open("a", encoding="utf-8") as log:
                self._child = self._popen(
                    self._command,
                    cwd=self._working_directory,
                    stdin=subprocess.DEVNULL,
                    stdout=log,
                    stderr=log,
                    text=True,
                )
                for signal_number in (signal.SIGINT, signal.SIGTERM):
                    previous_handlers[signal_number] = signal.getsignal(signal_number)
                    signal.signal(signal_number, self._forward_shutdown)
                self._publish(AlphaSupervisorState.READY)
                exit_code = self._child.wait()
                self._child = None
            final_state = AlphaSupervisorState.STOPPED if exit_code == 0 else AlphaSupervisorState.FAILED
            self._publish(final_state, exit_code=exit_code)
            return exit_code
        except Exception as error:
            self._publish(AlphaSupervisorState.FAILED, reason=type(error).__name__)
            return 1
        finally:
            for signal_number, previous in previous_handlers.items():
                signal.signal(signal_number, previous)
            self._child = None
            self._lock.release()

    def _forward_shutdown(self, _signal_number: int, _frame: object) -> None:
        self._publish(AlphaSupervisorState.STOPPING)
        if self._child is not None and self._child.poll() is None:
            self._child.terminate()

    def _publish(
        self,
        state: AlphaSupervisorState,
        *,
        exit_code: int | None = None,
        reason: str | None = None,
    ) -> None:
        snapshot = AlphaSupervisorSnapshot(
            "alpha_supervisor_state.v1",
            state,
            os.getpid() if state not in {AlphaSupervisorState.STOPPED} else None,
            self._child.pid if self._child is not None and self._child.poll() is None else None,
            self._started_at,
            self._now(),
            exit_code,
            reason,
            self._build_identity,
        )
        self._atomic_json(snapshot.to_dict())

    def _atomic_json(self, payload: dict[str, Any]) -> None:
        self._state_path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with NamedTemporaryFile(
            "w", encoding="utf-8", dir=self._state_path.parent, delete=False
        ) as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
            temporary = Path(stream.name)
        os.chmod(temporary, 0o600)
        os.replace(temporary, self._state_path)

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()


def read_alpha_supervisor_state(path: Path) -> AlphaSupervisorSnapshot | None:
    if not path.is_file():
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        return AlphaSupervisorSnapshot(
            payload["schema"],
            AlphaSupervisorState(payload["state"]),
            payload.get("supervisor_pid"),
            payload.get("runtime_pid"),
            payload.get("started_at"),
            payload["updated_at"],
            payload.get("exit_code"),
            payload.get("reason"),
            payload.get("build_identity"),
        )
    except (KeyError, TypeError, ValueError, json.JSONDecodeError):
        return None
