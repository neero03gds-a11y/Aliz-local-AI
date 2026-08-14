"""Supervised Core and Dashboard runtime stack for the Developer Alpha."""

from __future__ import annotations

import argparse
import os
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence


TOKEN_MINIMUM_LENGTH = 32
TOKEN_MAXIMUM_LENGTH = 256
DEFAULT_CORE_PORT = 8765
DEFAULT_DASHBOARD_PORT = 3010
DASHBOARD_DESKTOP_VIEWPORTS = ((1280, 800), (1440, 900), (1920, 1080))


def validate_session_token(token: str) -> str:
    """Reject tokens that cannot be accepted by the Core gateway."""
    if not TOKEN_MINIMUM_LENGTH <= len(token) <= TOKEN_MAXIMUM_LENGTH:
        raise ValueError("Dashboard session token must contain 32-256 characters.")
    return token


def discover_node_executable(environment: Mapping[str, str] = os.environ) -> Path | None:
    """Find Node without assuming that a GUI-launched app inherited shell PATH."""
    candidates = [
        environment.get("ALL_IS_ONE_NODE"),
        shutil.which("node", path=environment.get("PATH")),
        "/opt/homebrew/bin/node",
        "/usr/local/bin/node",
        "/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node",
        str(Path(environment["ProgramFiles"]) / "nodejs" / "node.exe")
        if environment.get("ProgramFiles") else None,
        str(
            Path.home()
            / ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node"
        ),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file() and os.access(candidate, os.X_OK):
            return Path(candidate).resolve()
    return None


def discover_venv_python(source_root: Path) -> Path | None:
    """Find the project virtual-environment interpreter on supported desktops."""
    for candidate in (
        source_root / ".venv" / "Scripts" / "python.exe",
        source_root / ".venv" / "bin" / "python",
    ):
        if candidate.is_file():
            # Keep the virtual-environment entry point itself. On POSIX this
            # is commonly a symlink to the base interpreter; resolving it
            # would discard the venv context and its installed packages.
            return candidate.absolute()
    return None


def discover_runtime_python(
    source_root: Path, environment: Mapping[str, str] = os.environ
) -> Path | None:
    """Use a project venv, or the current interpreter in a verified package."""
    python = discover_venv_python(source_root)
    if python is not None:
        return python
    if environment.get("ALL_IS_ONE_PACKAGED_RUNTIME") == "1":
        candidate = Path(sys.executable).absolute()
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return candidate
    return None


class AlphaRuntimeStack:
    """Keep the local Core and Dashboard alive as one shutdown domain."""

    def __init__(
        self,
        source_root: Path,
        *,
        node_executable: Path | None = None,
        core_port: int = DEFAULT_CORE_PORT,
        dashboard_port: int = DEFAULT_DASHBOARD_PORT,
        popen: Callable[..., subprocess.Popen[str]] = subprocess.Popen,
        sleep: Callable[[float], None] = time.sleep,
        environment: Mapping[str, str] = os.environ,
        token_factory: Callable[[], str] = lambda: secrets.token_urlsafe(32),
        launch_widget: bool = False,
    ) -> None:
        self._source_root = source_root.expanduser().resolve()
        self._node = node_executable or discover_node_executable(environment)
        self._core_port = core_port
        self._dashboard_port = dashboard_port
        self._popen = popen
        self._sleep = sleep
        self._environment = dict(environment)
        self._token_factory = token_factory
        self._launch_widget = launch_widget
        self._children: list[subprocess.Popen[str]] = []
        self._shutdown_requested = False

    def validate(self) -> None:
        python = discover_runtime_python(self._source_root, self._environment)
        main_py = self._source_root / "main.py"
        dashboard = self._source_root / "Presentation/Dashboard"
        production_server = dashboard / "node_modules/vinext/dist/server/prod-server.js"
        build = dashboard / "dist/server/index.js"
        launcher = self._source_root / "Development/Alpha/dashboard_server.mjs"
        missing = [
            str(path)
            for path in (main_py, production_server, build, launcher)
            if not path.is_file()
        ]
        if python is None:
            missing.append("project virtual-environment Python")
        if self._node is None:
            missing.append("Node.js executable (set ALL_IS_ONE_NODE)")
        if missing:
            raise RuntimeError("Developer Alpha runtime is incomplete: " + ", ".join(missing))

    def run(self) -> int:
        self.validate()
        token = validate_session_token(self._token_factory())
        python = discover_runtime_python(self._source_root, self._environment)
        if python is None:
            raise RuntimeError("Developer Alpha runtime is incomplete: project virtual-environment Python")
        dashboard = self._source_root / "Presentation/Dashboard"
        launcher = self._source_root / "Development/Alpha/dashboard_server.mjs"
        shared = dict(self._environment)
        shared.update(
            {
                "ALL_IS_ONE_DASHBOARD_TOKEN": token,
                "ALL_IS_ONE_CORE_API_BASE": f"http://127.0.0.1:{self._core_port}",
                "ALL_IS_ONE_CORE_TOKEN": token,
                "ALL_IS_ONE_DASHBOARD_ORIGIN": f"http://127.0.0.1:{self._dashboard_port}",
                "ALL_IS_ONE_ALPHA_RUNTIME": "1",
            }
        )
        core_command = (
            str(python),
            str(self._source_root / "main.py"),
            "web",
            "--port",
            str(self._core_port),
        )
        dashboard_command = (
            str(self._node),
            str(launcher),
            str(dashboard),
            str(self._dashboard_port),
        )
        previous_handlers: dict[int, Any] = {}
        try:
            self._children.append(
                self._popen(core_command, cwd=self._source_root, env=shared, text=True)
            )
            self._children.append(
                self._popen(dashboard_command, cwd=dashboard, env=shared, text=True)
            )
            if self._launch_widget:
                self._wait_until_ready(self._core_port, "Core")
                self._wait_until_ready(self._dashboard_port, "Dashboard")
                webbrowser.open(
                    f"http://127.0.0.1:{self._dashboard_port}/?mode=alpha&surface=widget"
                )
            for signal_number in (signal.SIGINT, signal.SIGTERM):
                previous_handlers[signal_number] = signal.getsignal(signal_number)
                signal.signal(signal_number, self._request_shutdown)
            while not self._shutdown_requested:
                for child in self._children:
                    exit_code = child.poll()
                    if exit_code is not None:
                        self._shutdown_children(except_process=child)
                        return int(exit_code)
                self._sleep(0.1)
            self._shutdown_children()
            return 0
        except Exception:
            self._shutdown_children()
            raise
        finally:
            for signal_number, previous in previous_handlers.items():
                signal.signal(signal_number, previous)
            self._children = []

    def _request_shutdown(self, _signal_number: int, _frame: object) -> None:
        self._shutdown_requested = True

    def _wait_until_ready(self, port: int, component: str, timeout: float = 120.0) -> None:
        """Do not expose the Widget until both local services really listen.

        A first native launch may legitimately wait for the owner to answer a
        macOS Keychain or privacy prompt.  Thirty seconds made the supervisor
        kill an otherwise healthy Core while that visible decision was still
        pending.
        """
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            for child in self._children:
                exit_code = child.poll()
                if exit_code is not None:
                    raise RuntimeError(f"{component} startup failed because a runtime child exited ({exit_code}).")
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.25):
                    return
            except OSError:
                self._sleep(0.1)
        raise RuntimeError(f"{component} did not become ready on loopback port {port}.")

    def _shutdown_children(self, except_process: subprocess.Popen[str] | None = None) -> None:
        for child in self._children:
            if child is except_process or child.poll() is not None:
                continue
            child.terminate()
        for child in self._children:
            if child is except_process or child.poll() is not None:
                continue
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=2)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ALL-is-One Developer Alpha runtime stack")
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--core-port", type=int, default=DEFAULT_CORE_PORT)
    parser.add_argument("--dashboard-port", type=int, default=DEFAULT_DASHBOARD_PORT)
    arguments = parser.parse_args(argv)
    try:
        return AlphaRuntimeStack(
            arguments.source_root,
            core_port=arguments.core_port,
            dashboard_port=arguments.dashboard_port,
            launch_widget=True,
        ).run()
    except (RuntimeError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
