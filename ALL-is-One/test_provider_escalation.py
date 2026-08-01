from Core.provider_escalation import (
    EscalationDataClass,
    EscalationReason,
    ProviderEscalationPolicy,
    ProviderEscalationPolicyService,
    ProviderEscalationRequest,
    ProviderEscalationStatus,
    ProviderRoute,
)


def request(**changes):
    values = {
        "reason": EscalationReason.LANGUAGE_ASSISTANCE,
        "route": ProviderRoute.REMOTE,
        "data_class": EscalationDataClass.NORMAL,
        "provider_id": "openai",
        "model_id": "language-model",
        "user_consent": False,
    }
    values.update(changes)
    return ProviderEscalationRequest(**values)


def test_remote_route_requires_explicit_consent_by_default() -> None:
    decision = ProviderEscalationPolicyService().evaluate(
        request(), policy=ProviderEscalationPolicy()
    )
    assert decision.status is ProviderEscalationStatus.CONSENT_REQUIRED
    assert not decision.may_call_provider
    assert not decision.called_provider


def test_remote_route_is_allowed_after_policy_and_consent() -> None:
    decision = ProviderEscalationPolicyService().evaluate(
        request(user_consent=True), policy=ProviderEscalationPolicy()
    )
    assert decision.status is ProviderEscalationStatus.ALLOWED
    assert decision.may_call_provider
    assert not decision.called_provider


def test_confidential_data_is_denied_remotely() -> None:
    decision = ProviderEscalationPolicyService().evaluate(
        request(data_class=EscalationDataClass.CONFIDENTIAL, user_consent=True),
        policy=ProviderEscalationPolicy(),
    )
    assert decision.status is ProviderEscalationStatus.DENIED


def test_local_provider_does_not_require_remote_consent() -> None:
    decision = ProviderEscalationPolicyService().evaluate(
        request(route=ProviderRoute.LOCAL, data_class=EscalationDataClass.PERSONAL),
        policy=ProviderEscalationPolicy(),
    )
    assert decision.status is ProviderEscalationStatus.ALLOWED
    assert not decision.called_provider


def test_disabled_route_is_denied() -> None:
    remote = ProviderEscalationPolicyService().evaluate(
        request(user_consent=True), policy=ProviderEscalationPolicy(allow_remote=False)
    )
    local = ProviderEscalationPolicyService().evaluate(
        request(route=ProviderRoute.LOCAL),
        policy=ProviderEscalationPolicy(allow_local=False),
    )
    assert remote.status is ProviderEscalationStatus.DENIED
    assert local.status is ProviderEscalationStatus.DENIED
