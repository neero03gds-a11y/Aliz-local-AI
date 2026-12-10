from __future__ import annotations

from unittest.mock import patch

from Platform.macOS.shortcuts_discovery import MacOSShortcutsDiscovery


@patch("Platform.macOS.shortcuts_discovery.platform.system", lambda: "Darwin")
def test_shortcuts_discovery_lists_only_normalised_names() -> None:
    discovery = MacOSShortcutsDiscovery(
        runner=lambda command: "  Open calendar  \nDaily review\nOpen calendar\n\n"
    )

    assert discovery.list() == ("Daily review", "Open calendar")
