from __future__ import annotations

import platform
from Platform.Windows.local_principal import WindowsLocalPrincipalProvider


def test_windows_sid_validation_accepts_only_opaque_sid_shape() -> None:
    assert WindowsLocalPrincipalProvider._is_valid_sid("S-1-5-21-123-456-789-1001") is True
    assert WindowsLocalPrincipalProvider._is_valid_sid("S-1-5") is True
    assert WindowsLocalPrincipalProvider._is_valid_sid("user@example") is False
    assert WindowsLocalPrincipalProvider._is_valid_sid("S-1") is False
    assert WindowsLocalPrincipalProvider._is_valid_sid(" S-1-5-18") is False


if platform.system() == "Windows":
    def test_windows_local_principal_reads_only_a_valid_opaque_sid() -> None:
        principal = WindowsLocalPrincipalProvider().read()

        assert principal.platform_id == "windows"
        assert principal.source == "windows.token.user_sid"
        assert WindowsLocalPrincipalProvider._is_valid_sid(principal.principal_id)
