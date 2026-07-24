"""Cross-platform repository path compatibility checks."""

from __future__ import annotations

import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _tracked_paths() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [path for path in result.stdout.split("\0") if path]


def test_tracked_paths_are_ascii() -> None:
    """Keep Git paths portable across macOS, Windows, and Linux."""
    non_ascii_paths = [path for path in _tracked_paths() if not path.isascii()]

    assert not non_ascii_paths, (
        "Git-tracked paths must use ASCII-only names for cross-platform "
        f"compatibility: {non_ascii_paths}"
    )


def test_tracked_paths_have_no_case_insensitive_collisions() -> None:
    """Avoid paths that collide on Windows' usual case-insensitive filesystem."""
    paths_by_casefolded_name: dict[str, str] = {}
    collisions: list[tuple[str, str]] = []

    for path in _tracked_paths():
        normalized_path = path.casefold()
        existing_path = paths_by_casefolded_name.setdefault(normalized_path, path)
        if existing_path != path:
            collisions.append((existing_path, path))

    assert not collisions, (
        "Git-tracked paths must not collide on case-insensitive filesystems: "
        f"{collisions}"
    )


if __name__ == "__main__":
    test_tracked_paths_are_ascii()
    test_tracked_paths_have_no_case_insensitive_collisions()
    print("repository path compatibility checks passed")
