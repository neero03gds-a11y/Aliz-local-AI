"""XDG-scoped resident entry point for the Linux Developer Alpha."""

from __future__ import annotations

import argparse
import os
import signal
import sys
from pathlib import Path

from Engine.alpha_supervisor import AlphaProcessSupervisor, read_alpha_supervisor_state


def xdg_state_home(environment: dict[str, str] | None = None) -> Path:
    values = environment if environment is not None else os.environ
    configured = values.get("XDG_STATE_HOME")
    return (
        Path(configured).expanduser()
        if configured
        else Path.home() / ".local" / "state"
    )


def application_state_root(environment: dict[str, str] | None = None) -> Path:
    return xdg_state_home(environment) / "all-is-one"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ALL-is-One Linux Developer Alpha")
    parser.add_argument("command", choices=("run", "status", "stop"))
    parser.add_argument("--source-root", type=Path, required=True)
    arguments = parser.parse_args(argv)
    source_root = arguments.source_root.expanduser().resolve()
    state_root = application_state_root()
    state_path = state_root / "runtime-state.json"

    if arguments.command == "status":
        snapshot = read_alpha_supervisor_state(state_path)
        if snapshot is None:
            print("ALL-is-One Linux Developer Alpha: not running")
            return 1
        build = f" ({snapshot.build_identity})" if snapshot.build_identity else ""
        print(f"ALL-is-One Linux Developer Alpha: {snapshot.state.value}{build}")
        return 0 if snapshot.state.value in {"starting", "ready", "stopping"} else 1

    if arguments.command == "stop":
        snapshot = read_alpha_supervisor_state(state_path)
        if snapshot is None or snapshot.supervisor_pid is None:
            print("ALL-is-One Linux Developer Alpha: not running")
            return 1
        try:
            os.kill(snapshot.supervisor_pid, signal.SIGTERM)
        except ProcessLookupError:
            print("ALL-is-One Linux Developer Alpha: stale runtime state")
            return 1
        print("ALL-is-One Linux Developer Alpha: shutdown requested")
        return 0

    runtime_stack = source_root / "Development" / "Alpha" / "runtime_stack.py"
    if not runtime_stack.is_file():
        print("Packaged Developer Alpha runtime is incomplete.", file=sys.stderr)
        return 2
    os.environ["ALL_IS_ONE_PACKAGED_RUNTIME"] = "1"
    return AlphaProcessSupervisor(
        (str(Path(sys.executable).absolute()), str(runtime_stack), "--source-root", str(source_root)),
        working_directory=source_root,
        application_support=state_root,
        log_directory=state_root / "logs",
        build_identity=os.environ.get("ALL_IS_ONE_BUILD_IDENTITY"),
    ).run()


if __name__ == "__main__":
    raise SystemExit(main())
