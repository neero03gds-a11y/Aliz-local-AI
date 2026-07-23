"""Interactive, local-only setup for remote-provider credentials on macOS."""

from __future__ import annotations

from collections.abc import Callable
from getpass import getpass

from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore


class RemoteProviderCredentialSetupError(ValueError):
    """Raised when an interactive credential setup cannot be completed safely."""


def configure_openai_credential(
    *,
    credential_store: MacOSRemoteProviderCredentialStore | None = None,
    read_secret: Callable[[str], str] = getpass,
) -> None:
    """Prompt locally without echoing, then save an OpenAI key to Keychain.

    The key is intentionally never returned, logged, written to configuration,
    or included in a diagnostic message.
    """
    api_key = read_secret("OpenAI API key (hidden input): ")
    if not api_key.strip():
        raise RemoteProviderCredentialSetupError("No API key was entered; nothing was saved.")
    (credential_store or MacOSRemoteProviderCredentialStore()).set_credential("openai", api_key)


def has_openai_credential(
    *, credential_store: MacOSRemoteProviderCredentialStore | None = None
) -> bool:
    """Return only whether the current user's OpenAI Keychain entry exists."""
    return (credential_store or MacOSRemoteProviderCredentialStore()).has_credential("openai")
