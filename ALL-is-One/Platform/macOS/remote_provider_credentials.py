"""macOS Keychain adapter for future remote-provider credentials.

The Core Security service asks only whether a credential is present. A future
provider adapter may obtain its own credential through this platform boundary;
the value never enters Engine configuration, diagnostics or Core state.
"""

from __future__ import annotations

from Platform.macOS.storage import MacOSKeychainKeyStore


class MacOSRemoteProviderCredentialStore:
    """Keep textual remote-provider credentials in the current user's Keychain."""

    _SERVICE = "org.allisone.remote-provider.credential"

    def __init__(self, keychain: MacOSKeychainKeyStore | None = None) -> None:
        self._keychain = keychain or MacOSKeychainKeyStore(service=self._SERVICE)

    def has_credential(self, provider_id: str) -> bool:
        return self._keychain.get_value(self._account(provider_id)) is not None

    def get_credential(self, provider_id: str) -> str | None:
        value = self._keychain.get_value(self._account(provider_id))
        return None if value is None else value.decode("utf-8")

    def set_credential(self, provider_id: str, value: str) -> None:
        if not value.strip():
            raise ValueError("A remote provider credential cannot be blank.")
        self._keychain.set_value(self._account(provider_id), value.encode("utf-8"))

    def delete_credential(self, provider_id: str) -> None:
        self._keychain.delete(self._account(provider_id))

    @staticmethod
    def _account(provider_id: str) -> str:
        if not provider_id.strip():
            raise ValueError("A remote provider credential requires a provider id.")
        return provider_id
