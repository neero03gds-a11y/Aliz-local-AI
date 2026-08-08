import json
from pathlib import Path

from Engine.alpha_supervisor import (
    AlphaInstanceLock,
    AlphaProcessSupervisor,
    AlphaSupervisorState,
    read_alpha_supervisor_state,
)


class FakeProcess:
    def __init__(self, pid: int = 4242, exit_code: int = 0) -> None:
        self.pid = pid
        self._exit_code = exit_code
        self.terminated = False

    def poll(self):
        return None if not self.terminated else self._exit_code

    def wait(self) -> int:
        return self._exit_code

    def terminate(self) -> None:
        self.terminated = True


def test_instance_lock_allows_only_one_holder(tmp_path: Path) -> None:
    first = AlphaInstanceLock(tmp_path / "runtime.lock")
    second = AlphaInstanceLock(tmp_path / "runtime.lock")

    assert first.acquire() is True
    assert second.acquire() is False
    first.release()
    assert second.acquire() is True
    second.release()


def test_supervisor_publishes_final_state_and_writes_private_runtime_files(tmp_path: Path) -> None:
    process = FakeProcess()

    def popen(*_args, **_kwargs):
        return process

    support = tmp_path / "support"
    logs = tmp_path / "logs"
    supervisor = AlphaProcessSupervisor(
        ("python", "main.py"),
        working_directory=tmp_path,
        application_support=support,
        log_directory=logs,
        popen=popen,
    )

    assert supervisor.run() == 0
    snapshot = read_alpha_supervisor_state(support / "runtime-state.json")
    assert snapshot is not None
    assert snapshot.state is AlphaSupervisorState.STOPPED
    assert snapshot.runtime_pid is None
    assert snapshot.exit_code == 0
    assert (logs / "resident-runtime.log").is_file()
    assert (support / "runtime-state.json").stat().st_mode & 0o777 == 0o600


def test_supervisor_persists_the_exact_build_identity(tmp_path: Path) -> None:
    support = tmp_path / "support"
    supervisor = AlphaProcessSupervisor(
        ("runtime",),
        working_directory=tmp_path,
        application_support=support,
        log_directory=tmp_path / "logs",
        build_identity="0.1.0+integrity.abc123",
        popen=lambda *args, **kwargs: FakeProcess(0),
    )

    assert supervisor.run() == 0
    snapshot = read_alpha_supervisor_state(support / "runtime-state.json")
    assert snapshot is not None
    assert snapshot.build_identity == "0.1.0+integrity.abc123"


def test_supervisor_reports_child_failure_without_retry_loop(tmp_path: Path) -> None:
    def popen(*_args, **_kwargs):
        return FakeProcess(exit_code=7)

    support = tmp_path / "support"
    supervisor = AlphaProcessSupervisor(
        ("python", "main.py"),
        working_directory=tmp_path,
        application_support=support,
        log_directory=tmp_path / "logs",
        popen=popen,
    )

    assert supervisor.run() == 7
    payload = json.loads((support / "runtime-state.json").read_text(encoding="utf-8"))
    assert payload["state"] == "failed"
    assert payload["exit_code"] == 7
