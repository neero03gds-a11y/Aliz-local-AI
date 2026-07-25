"""Focused checks for the bounded macOS local resource discovery foundation."""

from __future__ import annotations

import tempfile
from pathlib import Path
from unittest import TestCase

from Platform.resource_candidate import LocalResourceKind

try:
    from Platform.macOS.resource_discovery import MacOSLocalResourceDiscovery
except RuntimeError:
    MacOSLocalResourceDiscovery = None  # type: ignore[assignment,misc]


class MacOSLocalResourceDiscoveryTests(TestCase):
    def _discovery(self, home: Path, root: Path | None = None) -> MacOSLocalResourceDiscovery:
        return MacOSLocalResourceDiscovery(  # type: ignore[misc]
            home_directory=home,
            root=root,
            platform_name="Darwin",
        )

    def test_searches_names_without_reading_content_and_reports_resource_kind(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            project = home / "Projects" / "ALL-is-One_Project"
            project.mkdir(parents=True)
            (project / "private-not-read.txt").write_text("not inspected", encoding="utf-8")

            matches = self._discovery(home).search("all-is-one_project")

            self.assertEqual(1, len(matches))
            self.assertEqual("ALL-is-One_Project", matches[0].display_name)
            self.assertEqual(LocalResourceKind.DIRECTORY, matches[0].kind)
            self.assertEqual("Projects/ALL-is-One_Project", matches[0].relative_path)

    def test_search_is_unicode_and_case_insensitive_and_can_filter_kind(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / "Árvíztűrő Folder").mkdir()
            (home / "árvíztűrő-notes.txt").write_text("metadata only", encoding="utf-8")

            matches = self._discovery(home).search("ÁRVÍZTŰRŐ", kind=LocalResourceKind.DIRECTORY)

            self.assertEqual(1, len(matches))
            self.assertEqual("Árvíztűrő Folder", matches[0].display_name)
            self.assertEqual(LocalResourceKind.DIRECTORY, matches[0].kind)

    def test_search_does_not_enter_hidden_or_cache_directories(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / ".hidden").mkdir()
            (home / ".hidden" / "ALL-is-One_Project").mkdir()
            (home / "node_modules").mkdir()
            (home / "node_modules" / "ALL-is-One_Project").mkdir()
            (home / "Visible" / "ALL-is-One_Project").mkdir(parents=True)

            matches = self._discovery(home).search("all-is-one_project")

            self.assertEqual(["Visible/ALL-is-One_Project"], [item.relative_path for item in matches])

    def test_scope_cannot_expand_outside_the_signed_in_users_home(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            home = base / "home"
            home.mkdir()
            outside = base / "outside"
            outside.mkdir()

            with self.assertRaisesRegex(ValueError, "limited to the signed-in user's home"):
                self._discovery(home, outside)

    def test_search_does_not_report_a_home_link_that_targets_outside_the_scope(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            home = base / "home"
            home.mkdir()
            outside = base / "outside"
            outside.mkdir()
            (outside / "ALL-is-One_Project").mkdir()
            (home / "ALL-is-One_Project").symlink_to(outside / "ALL-is-One_Project")

            matches = self._discovery(home).search("all-is-one_project")

            self.assertEqual((), matches)

    def test_rejects_empty_queries_and_invalid_result_limits(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            discovery = self._discovery(Path(directory))

            with self.assertRaisesRegex(ValueError, "non-empty"):
                discovery.search("   ")
            with self.assertRaisesRegex(ValueError, "at least 1"):
                discovery.search("project", maximum_results=0)
