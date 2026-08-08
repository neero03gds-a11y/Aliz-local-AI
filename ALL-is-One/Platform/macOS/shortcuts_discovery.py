"""Read-only translation of the macOS Shortcuts catalog."""

from __future__ import annotations

import platform
import subprocess
from collections.abc import Callable


class MacOSShortcutsDiscovery:
    """List shortcut names without running, editing or inspecting a shortcut."""

    def __init__(
        self,
        *,
        runner: Callable[[tuple[str, ...]], str] | None = None,
        platform_name: str | None = None,
    ) -> None:
        if (platform_name or platform.system()) != "Darwin":
            raise RuntimeError("macOS Shortcuts discovery can run only on macOS.")
        self._runner = runner or self._run_list

    def list(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        if maximum_results < 1:
            raise ValueError("Shortcut listing requires a positive result limit.")
        output = self._runner(("/usr/bin/shortcuts", "list"))
        names = {line.strip() for line in output.splitlines() if line.strip()}
        return tuple(sorted(names, key=str.casefold))[:maximum_results]

    @staticmethod
    def _run_list(command: tuple[str, ...]) -> str:
        completed = subprocess.run(command, check=True, shell=False, capture_output=True, text=True)
        return completed.stdout
