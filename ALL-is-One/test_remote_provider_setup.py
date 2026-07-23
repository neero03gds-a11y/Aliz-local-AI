from __future__ import annotations

from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore
from Platform.macOS.remote_provider_setup import (
    RemoteProviderCredentialSetupError,
    configure_openai_credential,
    has_openai_credential,
)


class FakeKeychain:
    def __init__(self) -> None:
        self.values: dict[str, bytes] = {}

    def get_value(self, account: str) -> bytes | None:
        return self.values.get(account)

    def set_value(self, account: str, value: bytes) -> None:
        self.values[account] = value

    def delete(self, account: str) -> None:
        self.values.pop(account, None)


def _store() -> MacOSRemoteProviderCredentialStore:
    return MacOSRemoteProviderCredentialStore(FakeKeychain())  # type: ignore[arg-type]


def test_openai_setup_uses_hidden_input_and_saves_only_to_secret_store() -> None:
    store = _store()
    prompts: list[str] = []

    def read_secret(prompt: str) -> str:
        prompts.append(prompt)
        return "test-openai-key"

    configure_openai_credential(credential_store=store, read_secret=read_secret)

    assert prompts == ["OpenAI API key (hidden input): "]
    assert has_openai_credential(credential_store=store)
    assert store.get_credential("openai") == "test-openai-key"


def test_openai_setup_rejects_blank_input_without_creating_a_credential() -> None:
    store = _store()
    try:
        configure_openai_credential(credential_store=store, read_secret=lambda _prompt: "  ")
    except RemoteProviderCredentialSetupError as error:
        assert "nothing was saved" in str(error)
    else:
        raise AssertionError("Blank OpenAI credentials must be rejected.")
    assert not has_openai_credential(credential_store=store)
