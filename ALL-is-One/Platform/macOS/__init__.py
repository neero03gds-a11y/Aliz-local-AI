"""Native macOS platform adapters."""

from Platform.macOS.storage import MacOSEncryptedStoreBackend, MacOSKeychainKeyStore
from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore
from Platform.macOS.remote_provider_setup import configure_openai_credential, has_openai_credential

__all__ = [
    "MacOSEncryptedStoreBackend",
    "MacOSKeychainKeyStore",
    "MacOSRemoteProviderCredentialStore",
    "configure_openai_credential",
    "has_openai_credential",
]
