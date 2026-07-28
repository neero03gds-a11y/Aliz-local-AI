from Platform.macOS.fresh_authentication_discovery import MacOSFreshAuthenticationDiscovery


def test_discovery_reports_only_capability_facts(tmp_path) -> None:
    result = MacOSFreshAuthenticationDiscovery(tmp_path / "missing").discover()
    assert result == {"available": False, "status": "discovered_only", "native_ui_started": False, "biometric_data_read": False, "password_read": False}
