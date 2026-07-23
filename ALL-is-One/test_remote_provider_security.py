from __future__ import annotations

from dataclasses import dataclass

from Core.remote_provider_security import (
    RemoteAuthorizationStatus,
    RemoteDataClass,
    RemoteProviderProfile,
    RemoteProviderSecurityService,
    RemoteRequestSummary,
    RemoteTransmissionApproval,
)
from Platform.macOS.remote_provider_credentials import MacOSRemoteProviderCredentialStore


@dataclass
class FakeCredentialPresence:
    available: bool = True

    def has_credential(self, _provider_id: str) -> bool:
        return self.available


class FakeKeychain:
    def __init__(self) -> None:
        self.values: dict[str, bytes] = {}

    def get_value(self, account: str) -> bytes | None:
        return self.values.get(account)

    def set_value(self, account: str, value: bytes) -> None:
        self.values[account] = value

    def delete(self, account: str) -> None:
        self.values.pop(account, None)


def _service(*, available: bool = True) -> RemoteProviderSecurityService:
    return RemoteProviderSecurityService(
        (
            RemoteProviderProfile(
                "openai",
                "https://api.openai.com/v1",
                organization_id="organization-reference",
                project_id="project-reference",
                permitted_models=("model-a",),
            ),
        ),
        credential_presence=FakeCredentialPresence(available),
    )


def _summary(data: frozenset[RemoteDataClass] | None = None) -> RemoteRequestSummary:
    return RemoteRequestSummary(
        "openai",
        "model-a",
        "request-1",
        data or frozenset({RemoteDataClass.USER_MESSAGE, RemoteDataClass.VERIFIED_SESSION_CONTEXT}),
    )


def test_remote_provider_requires_explicit_matching_consent() -> None:
    summary = _summary()
    decision = _service().evaluate(summary, None)
    assert decision.status is RemoteAuthorizationStatus.CONSENT_REQUIRED

    approved = _service().evaluate(
        summary,
        RemoteTransmissionApproval("openai", "request-1", summary.data_classes),
    )
    assert approved.status is RemoteAuthorizationStatus.PERMITTED
    assert approved.diagnostic()["route"] == "remote"
    assert approved.diagnostic()["contains"] == ("user_message", "verified_session_context")
    assert approved.diagnostic()["endpoint"] == "https://api.openai.com/v1"


def test_remote_provider_rejects_absent_credentials_and_disallowed_data() -> None:
    summary = _summary()
    missing = _service(available=False).evaluate(
        summary,
        RemoteTransmissionApproval("openai", "request-1", summary.data_classes),
    )
    assert missing.status is RemoteAuthorizationStatus.CREDENTIAL_NOT_AVAILABLE

    private_summary = _summary(frozenset({RemoteDataClass.USER_MESSAGE, RemoteDataClass.MEMORY}))
    blocked = _service().evaluate(
        private_summary,
        RemoteTransmissionApproval("openai", "request-1", private_summary.data_classes),
    )
    assert blocked.status is RemoteAuthorizationStatus.DATA_CLASS_NOT_PERMITTED


def test_remote_provider_requires_known_provider_and_permitted_model() -> None:
    unknown = RemoteProviderSecurityService((), credential_presence=FakeCredentialPresence()).evaluate(
        _summary(), None
    )
    assert unknown.status is RemoteAuthorizationStatus.PROVIDER_NOT_CONFIGURED

    wrong_model = _service().evaluate(
        RemoteRequestSummary("openai", "different-model", "request-1", frozenset()), None
    )
    assert wrong_model.status is RemoteAuthorizationStatus.MODEL_NOT_PERMITTED


def test_macos_remote_provider_credential_store_keeps_secret_out_of_configuration() -> None:
    keychain = FakeKeychain()
    store = MacOSRemoteProviderCredentialStore(keychain)  # type: ignore[arg-type]
    assert not store.has_credential("openai")
    store.set_credential("openai", "secret-value")
    assert store.has_credential("openai")
    assert store.get_credential("openai") == "secret-value"
    store.delete_credential("openai")
    assert store.get_credential("openai") is None
