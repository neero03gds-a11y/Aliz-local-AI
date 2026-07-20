from Platform.macOS.discovery import MacOSDiscovery


def test_discovery_returns_complete_snapshot() -> None:
    data = MacOSDiscovery().run()

    assert set(data) == {
        "identity", "platform", "hardware", "software", "runtime",
        "filesystem", "network", "ai", "devices",
    }
    assert data["identity"]["adapter"] == "macOS"
    assert data["platform"]["system"] == "Darwin"
    assert data["hardware"]["memory"]["total_bytes"] > 0
    assert data["filesystem"]["home_exists"] is True
    assert isinstance(data["network"]["interfaces"], dict)


if __name__ == "__main__":
    from pprint import pprint

    pprint(MacOSDiscovery().run())
