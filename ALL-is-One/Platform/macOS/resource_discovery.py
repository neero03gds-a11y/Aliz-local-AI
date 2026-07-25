"""Bounded, read-only discovery of named resources in the local macOS home.

This module deliberately does not call ``open``, Finder, Spotlight, a shell,
or an AI provider.  It provides facts for a future Core-governed selection and
approved-action workflow.
"""

from __future__ import annotations

import os
import platform
import unicodedata
from pathlib import Path

from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


class MacOSLocalResourceDiscovery:
    """Find name matches under the signed-in user's own home directory.

    The bounded scope protects against turning a simple user request into a
    machine-wide scan.  Callers may narrow the root further, but never expand
    it outside the configured home directory.
    """

    _SKIPPED_DIRECTORY_NAMES = frozenset({".Trash", "Library", "node_modules", "__pycache__"})

    def __init__(
        self,
        *,
        home_directory: str | Path | None = None,
        root: str | Path | None = None,
        platform_name: str | None = None,
    ) -> None:
        self._platform_name = platform_name or platform.system()
        if self._platform_name != "Darwin":
            raise RuntimeError("MacOSLocalResourceDiscovery can run only on macOS.")

        self._home_directory = Path(home_directory or Path.home()).expanduser().resolve()
        requested_root = Path(root or self._home_directory).expanduser().resolve()
        if not requested_root.is_dir():
            raise ValueError("Local resource search root must be an existing directory.")
        if not self._is_within(requested_root, self._home_directory):
            raise ValueError("Local resource search is limited to the signed-in user's home directory.")
        self._root = requested_root

    def search(
        self,
        name_query: str,
        *,
        maximum_results: int = 20,
        kind: LocalResourceKind | None = None,
    ) -> tuple[LocalResourceCandidate, ...]:
        """Return deterministic, name-only matches without reading content.

        Search is case- and Unicode-normalization-insensitive so a user does
        not need to know the platform's exact filename representation. Hidden
        and high-churn/cache directories are excluded from the first safe
        foundation. Permission-denied subtrees are skipped rather than making
        a normal search fail.
        """
        query = self._normalized_query(name_query)
        if maximum_results < 1:
            raise ValueError("maximum_results must be at least 1.")

        matches: list[LocalResourceCandidate] = []
        for current_root, directories, filenames in os.walk(
            self._root, topdown=True, followlinks=False, onerror=lambda _error: None
        ):
            directories[:] = [
                directory
                for directory in directories
                if not self._skip_directory_name(directory)
            ]
            current = Path(current_root)
            for entry_name, entry_kind in self._matching_entries(directories, filenames, query):
                if kind is not None and entry_kind is not kind:
                    continue
                candidate = current / entry_name
                # A link located in the home directory can point outside the
                # bounded scope.  It is not a trustworthy local candidate for
                # the first foundation, so do not report it at all.
                if candidate.is_symlink():
                    continue
                matches.append(
                    LocalResourceCandidate(
                        display_name=entry_name,
                        absolute_path=str(candidate),
                        relative_path=str(candidate.relative_to(self._root)),
                        kind=entry_kind,
                    )
                )

        ordered = sorted(
            matches,
            key=lambda item: (self._normalise(item.display_name), self._normalise(item.absolute_path)),
        )
        return tuple(ordered[:maximum_results])

    @staticmethod
    def _matching_entries(
        directories: list[str], filenames: list[str], query: str
    ) -> tuple[tuple[str, LocalResourceKind], ...]:
        directory_matches = (
            (name, LocalResourceKind.DIRECTORY)
            for name in directories
            if query in MacOSLocalResourceDiscovery._normalise(name)
        )
        file_matches = (
            (name, LocalResourceKind.FILE)
            for name in filenames
            if query in MacOSLocalResourceDiscovery._normalise(name)
        )
        return tuple((*directory_matches, *file_matches))

    @classmethod
    def _skip_directory_name(cls, name: str) -> bool:
        return name.startswith(".") or name in cls._SKIPPED_DIRECTORY_NAMES

    @classmethod
    def _normalized_query(cls, value: str) -> str:
        query = cls._normalise(value.strip())
        if not query:
            raise ValueError("Local resource search requires a non-empty name query.")
        return query

    @staticmethod
    def _normalise(value: str) -> str:
        return unicodedata.normalize("NFC", value).casefold()

    @staticmethod
    def _is_within(candidate: Path, parent: Path) -> bool:
        try:
            candidate.relative_to(parent)
        except ValueError:
            return False
        return True
