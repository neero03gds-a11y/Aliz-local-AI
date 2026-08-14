#!/usr/bin/env python3
"""Fixed user-scope launcher for the installed Linux Developer Alpha."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path


def installed_source_root(executable: Path | None = None) -> Path:
    launcher = (executable or Path(__file__)).absolute()
    prefix = launcher.parent.parent
    current = prefix / "lib" / "all-is-one" / "current"
    source_root = current / "runtime" / "ALL-is-One"
    if not current.is_symlink() or not source_root.is_dir():
        raise RuntimeError("The verified Linux Developer Alpha runtime is unavailable.")
    return source_root.resolve()


def main(argv: list[str] | None = None) -> int:
    arguments = list(argv if argv is not None else sys.argv[1:])
    if len(arguments) != 1 or arguments[0] not in {"run", "status", "stop"}:
        print("Use: all-is-one-alpha {run|status|stop}", file=sys.stderr)
        return 2
    try:
        source_root = installed_source_root()
        metadata = json.loads(
            (source_root.parent.parent / "build-metadata.json").read_text(encoding="utf-8")
        )
    except (OSError, RuntimeError, json.JSONDecodeError) as error:
        print(str(error), file=sys.stderr)
        return 2
    os.environ["ALL_IS_ONE_BUILD_IDENTITY"] = str(metadata.get("build_identity", "unknown"))
    os.environ["ALL_IS_ONE_PACKAGED_RUNTIME"] = "1"
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.path.insert(0, str(source_root))
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        from Development.Alpha.linux_resident import main as resident_main

        return resident_main([arguments[0], "--source-root", str(source_root)])
    finally:
        sys.dont_write_bytecode = previous


if __name__ == "__main__":
    raise SystemExit(main())
