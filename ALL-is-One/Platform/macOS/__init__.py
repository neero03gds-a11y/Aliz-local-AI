"""Native macOS platform adapters with lazy platform-specific exports."""

from __future__ import annotations

from typing import Any

__all__ = [
    "MacOSEncryptedStoreBackend",
    "MacOSKeychainKeyStore",
    "MacOSRemoteProviderCredentialStore",
    "MacOSLocalResourceDiscovery",
    "configure_openai_credential",
    "has_openai_credential",
]


def __getattr__(name: str) -> Any:
    if name in {"MacOSEncryptedStoreBackend", "MacOSKeychainKeyStore"}:
        from Platform.macOS.storage import MacOSEncryptedStoreBackend, MacOSKeychainKeyStore

        return {"MacOSEncryptedStoreBackend": MacOSEncryptedStoreBackend,
                "MacOSKeychainKeyStore": MacOSKeychainKeyStore}[name]
    if name == "MacOSRemoteProviderCredentialStore":
        from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore

        return MacOSRemoteProviderCredentialStore
    if name == "MacOSLocalResourceDiscovery":
        from Platform.macOS.resource_discovery import MacOSLocalResourceDiscovery

        return MacOSLocalResourceDiscovery
    if name in {"configure_openai_credential", "has_openai_credential"}:
        from Platform.macOS.remote_provider_setup import configure_openai_credential, has_openai_credential

        return {"configure_openai_credential": configure_openai_credential,
                "has_openai_credential": has_openai_credential}[name]
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
