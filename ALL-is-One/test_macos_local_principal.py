from __future__ import annotations

import platform
import unittest

if platform.system() != "Darwin":
    raise unittest.SkipTest("macOS local-principal tests require macOS Directory Services.")

from Platform.macOS.local_principal import MacOSLocalPrincipalProvider


def test_macos_generated_uid_parser_returns_only_the_opaque_identifier() -> None:
    assert MacOSLocalPrincipalProvider._generated_uid("GeneratedUID: ABCD-1234\n") == "ABCD-1234"


def test_macos_generated_uid_parser_rejects_missing_identifier() -> None:
    try:
        MacOSLocalPrincipalProvider._generated_uid("NFSHomeDirectory: /Users/example\n")
    except RuntimeError as error:
        assert "GeneratedUID" in str(error)
    else:
        raise AssertionError("A missing opaque macOS identifier must be rejected.")
