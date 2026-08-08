from __future__ import annotations

from Platform.macOS.shortcuts_discovery import MacOSShortcutsDiscovery


def test_shortcuts_discovery_lists_only_normalised_names() -> None:
    discovery = MacOSShortcutsDiscovery(
        runner=lambda command: "  Open calendar  \nDaily review\nOpen calendar\n\n",
        platform_name="Darwin",
    )

    assert discovery.list() == ("Daily review", "Open calendar")
