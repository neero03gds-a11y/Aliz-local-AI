import platform
import unittest

if platform.system() != "Darwin":
    raise unittest.SkipTest("MacOSDiscovery can run only on macOS.")

import plistlib
from pathlib import Path
from tempfile import TemporaryDirectory

from Platform.macOS.discovery import MacOSDiscovery


def test_discovery_returns_complete_snapshot() -> None:
    data = MacOSDiscovery().run()

    assert set(data) == {
        "identity", "platform", "hardware", "software", "runtime",
        "filesystem", "network", "ai", "devices", "voice", "accessibility",
        "clipboard", "notifications", "productivity",
        "screen_observation",
    }
    assert data["identity"]["adapter"] == "macOS"
    assert data["platform"]["system"] == "Darwin"
    assert data["hardware"]["memory"]["total_bytes"] > 0
    assert data["filesystem"]["home_exists"] is True
    assert isinstance(data["network"]["interfaces"], dict)
    assert data["voice"]["speech_output"]["status"] == "discovered_only"
    assert data["voice"]["speech_input"]["status"] in {
        "ready_for_explicit_integration",
        "permission_not_determined",
        "permission_denied",
        "not_available",
        "native_status_probe_unavailable",
    }
    assert data["accessibility"]["prompt_started"] is False
    assert data["accessibility"]["status"] in {
        "trusted", "permission_required", "native_status_probe_unavailable",
    }
    assert data["clipboard"]["reads_content"] is False
    assert data["notifications"]["prompt_started"] is False
    assert data["productivity"]["reads_content"] is False
    assert data["productivity"]["prompt_started"] is False
    assert data["screen_observation"]["reads_content"] is False
    assert data["screen_observation"]["prompt_started"] is False
    assert data["screen_observation"]["status"] in {
        "authorized", "permission_required", "native_status_probe_unavailable",
    }


def test_application_catalog_reads_bundle_metadata_without_launching_an_application() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        bundle = root / "Example.app" / "Contents"
        bundle.mkdir(parents=True)
        with (bundle / "Info.plist").open("wb") as destination:
            plistlib.dump(
                {
                    "CFBundleDisplayName": "Example Application",
                    "CFBundleIdentifier": "org.example.application",
                    "CFBundleShortVersionString": "1.2.3",
                },
                destination,
            )

        catalog = MacOSDiscovery._application_catalog((root,))

        assert catalog == [
            {
                "name": "Example Application",
                "bundle_id": "org.example.application",
                "version": "1.2.3",
                "path": str(root / "Example.app"),
            }
        ]


def test_tool_catalog_checks_command_presence_without_executing_tools() -> None:
    catalog = MacOSDiscovery._tool_catalog(lambda command: "/opt/bin/git" if command == "git" else None)

    assert catalog["git"] == {"command": "git", "role": "version_control", "available": True}
    assert catalog["vscode"]["available"] is False


def test_application_catalog_falls_back_to_bundle_name_when_metadata_is_invalid() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        bundle = root / "Broken Metadata.app" / "Contents"
        bundle.mkdir(parents=True)
        (bundle / "Info.plist").write_text("not a plist", encoding="utf-8")

        catalog = MacOSDiscovery._application_catalog((root,))

        assert catalog == [
            {
                "name": "Broken Metadata",
                "bundle_id": None,
                "version": None,
                "path": str(root / "Broken Metadata.app"),
            }
        ]


if __name__ == "__main__":
    from pprint import pprint

    pprint(MacOSDiscovery().run())
