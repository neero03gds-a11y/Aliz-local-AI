from pathlib import Path

from Development.Alpha.runtime_stack import (
    AlphaRuntimeStack,
    DASHBOARD_DESKTOP_VIEWPORTS,
    discover_node_executable,
    discover_runtime_python,
    discover_venv_python,
    validate_session_token,
)


class FakeProcess:
    next_pid = 5000

    def __init__(self, exit_after_polls: int | None = None, exit_code: int = 0) -> None:
        self.pid = FakeProcess.next_pid
        FakeProcess.next_pid += 1
        self.exit_after_polls = exit_after_polls
        self.exit_code = exit_code
        self.polls = 0
        self.terminated = False
        self.killed = False

    def poll(self):
        if self.terminated or self.killed:
            return 0
        self.polls += 1
        if self.exit_after_polls is not None and self.polls >= self.exit_after_polls:
            return self.exit_code
        return None

    def terminate(self) -> None:
        self.terminated = True

    def kill(self) -> None:
        self.killed = True

    def wait(self, timeout=None) -> int:
        return self.exit_code


def make_runtime(tmp_path: Path) -> tuple[Path, Path]:
    required = (
        ".venv/Scripts/python.exe",
        "main.py",
        "Presentation/Dashboard/node_modules/vinext/dist/server/prod-server.js",
        "Presentation/Dashboard/dist/server/index.js",
        "Development/Alpha/dashboard_server.mjs",
    )
    for relative in required:
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
    node = tmp_path / "node"
    node.touch(mode=0o700)
    return tmp_path, node


def test_stack_passes_one_private_token_to_both_children(tmp_path: Path) -> None:
    source_root, node = make_runtime(tmp_path)
    calls = []
    processes = [FakeProcess(exit_after_polls=1), FakeProcess()]

    def popen(command, **kwargs):
        calls.append((command, kwargs))
        return processes[len(calls) - 1]

    stack = AlphaRuntimeStack(
        source_root,
        node_executable=node,
        popen=popen,
        sleep=lambda _seconds: None,
        token_factory=lambda: "t" * 32,
    )

    assert stack.run() == 0
    assert len(calls) == 2
    assert calls[0][1]["env"]["ALL_IS_ONE_DASHBOARD_TOKEN"] == "t" * 32
    assert calls[1][1]["env"]["ALL_IS_ONE_CORE_TOKEN"] == "t" * 32
    assert calls[0][1]["env"]["ALL_IS_ONE_DASHBOARD_ORIGIN"] == "http://127.0.0.1:3010"
    assert calls[0][1]["env"]["ALL_IS_ONE_ALPHA_RUNTIME"] == "1"
    assert all("t" * 32 not in command for command, _kwargs in calls)
    assert processes[1].terminated is True


def test_stack_uses_loopback_only_addresses(tmp_path: Path) -> None:
    source_root, node = make_runtime(tmp_path)
    calls = []

    def popen(command, **kwargs):
        calls.append((command, kwargs))
        return FakeProcess(exit_after_polls=1 if len(calls) == 1 else None)

    AlphaRuntimeStack(
        source_root,
        node_executable=node,
        popen=popen,
        sleep=lambda _seconds: None,
        token_factory=lambda: "x" * 32,
    ).run()

    assert calls[0][1]["env"]["ALL_IS_ONE_CORE_API_BASE"] == "http://127.0.0.1:8765"
    assert calls[1][0][-1] == "3010"
    assert Path(calls[1][0][-2]).parts[-2:] == ("Presentation", "Dashboard")


def test_dashboard_alpha_declares_desktop_viewports_only() -> None:
    assert DASHBOARD_DESKTOP_VIEWPORTS == ((1280, 800), (1440, 900), (1920, 1080))
    assert all(width >= 1280 and height >= 800 for width, height in DASHBOARD_DESKTOP_VIEWPORTS)


def test_stack_stops_core_when_dashboard_cannot_start(tmp_path: Path) -> None:
    source_root, node = make_runtime(tmp_path)
    core = FakeProcess()
    calls = 0

    def popen(_command, **_kwargs):
        nonlocal calls
        calls += 1
        if calls == 2:
            raise OSError("dashboard launch failed")
        return core

    stack = AlphaRuntimeStack(
        source_root,
        node_executable=node,
        popen=popen,
        sleep=lambda _seconds: None,
        token_factory=lambda: "x" * 32,
    )
    try:
        stack.run()
    except OSError:
        pass
    else:
        raise AssertionError("Dashboard launch failure was hidden.")

    assert core.terminated is True


def test_token_length_is_enforced() -> None:
    try:
        validate_session_token("short")
    except ValueError as error:
        assert "32-256" in str(error)
    else:
        raise AssertionError("Short session token was accepted.")


def test_node_override_is_discovered(tmp_path: Path) -> None:
    node = tmp_path / "node"
    node.touch(mode=0o700)
    assert discover_node_executable({"ALL_IS_ONE_NODE": str(node), "PATH": ""}) == node.resolve()


def test_virtual_environment_python_is_discovered_on_windows_layout(tmp_path: Path) -> None:
    python = tmp_path / ".venv" / "Scripts" / "python.exe"
    python.parent.mkdir(parents=True)
    python.touch()

    assert discover_venv_python(tmp_path) == python.resolve()


def test_virtual_environment_python_keeps_posix_symlink_entry_point(tmp_path: Path) -> None:
    base_python = tmp_path / "base" / "python"
    base_python.parent.mkdir(parents=True)
    base_python.touch()
    python = tmp_path / ".venv" / "bin" / "python"
    python.parent.mkdir(parents=True)
    python.symlink_to(base_python)

    assert discover_venv_python(tmp_path) == python.absolute()


def test_packaged_runtime_uses_current_python_only_with_explicit_marker(tmp_path: Path) -> None:
    assert discover_runtime_python(tmp_path, {}) is None
    assert discover_runtime_python(
        tmp_path, {"ALL_IS_ONE_PACKAGED_RUNTIME": "1"}
    ) == Path(__import__("sys").executable).absolute()
