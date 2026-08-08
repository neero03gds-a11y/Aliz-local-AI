"""Entry point used by the thin macOS Developer Alpha application bundle."""

from __future__ import annotations

import argparse
import os
import signal
import sys
from pathlib import Path

from Engine.alpha_supervisor import AlphaProcessSupervisor, read_alpha_supervisor_state


def default_application_support() -> Path:
    return Path.home() / "Library" / "Application Support" / "ALL-is-One"


def default_log_directory() -> Path:
    return Path.home() / "Library" / "Logs" / "ALL-is-One"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ALL-is-One Resident Developer Alpha")
    parser.add_argument("command", choices=("run", "status", "stop"))
    parser.add_argument("--source-root", type=Path, required=True)
    arguments = parser.parse_args(argv)
    source_root = arguments.source_root.expanduser().resolve()
    state_path = default_application_support() / "runtime-state.json"

    if arguments.command == "status":
        snapshot = read_alpha_supervisor_state(state_path)
        if snapshot is None:
            print("ALL-is-One Developer Alpha: not running")
            return 1
        build = f" ({snapshot.build_identity})" if snapshot.build_identity else ""
        print(f"ALL-is-One Developer Alpha: {snapshot.state.value}{build}")
        return 0 if snapshot.state.value in {"starting", "ready", "stopping"} else 1

    if arguments.command == "stop":
        snapshot = read_alpha_supervisor_state(state_path)
        if snapshot is None or snapshot.supervisor_pid is None:
            print("ALL-is-One Developer Alpha: not running")
            return 1
        try:
            os.kill(snapshot.supervisor_pid, signal.SIGTERM)
        except ProcessLookupError:
            print("ALL-is-One Developer Alpha: stale runtime state")
            return 1
        print("ALL-is-One Developer Alpha: shutdown requested")
        return 0

    python = source_root / ".venv" / "bin" / "python"
    runtime_stack = source_root / "Development" / "Alpha" / "runtime_stack.py"
    if not python.is_file() or not runtime_stack.is_file():
        print("Developer source runtime is incomplete.", file=sys.stderr)
        return 2
    return AlphaProcessSupervisor(
        (str(python), str(runtime_stack), "--source-root", str(source_root)),
        working_directory=source_root,
        application_support=default_application_support(),
        log_directory=default_log_directory(),
        build_identity=os.environ.get("ALL_IS_ONE_BUILD_IDENTITY"),
    ).run()


if __name__ == "__main__":
    raise SystemExit(main())
