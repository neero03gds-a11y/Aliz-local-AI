from datetime import datetime, timezone

import pytest

from Core.user_interaction import (
    UserCommunicationMode,
    UserInteractionResponse,
    UserInteractionStatus,
)
from Interaction.dashboard_alpha_gateway import (
    handle_dashboard_alpha_intent,
    handle_dashboard_control_confirmation,
    handle_dashboard_control_outcome,
    handle_dashboard_control_status,
)


class CapturingGateway:
    def __init__(self, diagnostic=None) -> None:
        self.requests = []
        self.diagnostic = diagnostic or {}

    def handle_user_interaction(self, request):
        self.requests.append(request)
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            "Core response",
            self.diagnostic,
        )


def _intent(**changes):
    intent = {
        "id": "dashboard-intent-1",
        "name": "communication.message.submit",
        "origin": "LIVE",
        "timestamp": "2026-08-01T18:00:00+02:00",
        "target": "communication",
        "payload": {"message": "Szia", "mode": "write"},
    }
    intent.update(changes)
    return intent


def test_live_dashboard_message_routes_through_user_interaction_contract() -> None:
    gateway = CapturingGateway()
    result = handle_dashboard_alpha_intent(gateway, _intent())

    assert result["schema"] == "dashboard_intent_result.v1"
    assert result["human_message"] == "Core response"
    assert result["response_origin"] == "all_is_one_local"
    assert result["provider_id"] is None
    assert gateway.requests[0].source == "dashboard_alpha"
    assert gateway.requests[0].user_text == "Szia"


@pytest.mark.parametrize(
    "changes, message",
    [
        ({"origin": "PREVIEW"}, "Only LIVE"),
        ({"name": "security.lock.toggle"}, "Unsupported Dashboard Alpha intent"),
        ({"target": "platform"}, "Unsupported Dashboard communication target"),
        ({"payload": {"message": "Szia", "mode": "unknown"}}, "communication mode"),
    ],
)
def test_dashboard_alpha_gateway_rejects_non_chat_or_untrusted_intents(changes, message) -> None:
    with pytest.raises(ValueError, match=message):
        handle_dashboard_alpha_intent(CapturingGateway(), _intent(**changes))


def test_dashboard_alpha_gateway_preserves_remote_consent_boundary() -> None:
    gateway = CapturingGateway()
    handle_dashboard_alpha_intent(
        gateway,
        _intent(
            payload={
                "message": "Szia",
                "mode": "write",
                "provider_id": "openai",
                "model": "gpt-5.6-sol",
                "approve_remote_transmission": True,
            }
        ),
    )
    assert gateway.requests[0].provider_id == "openai"
    assert gateway.requests[0].approve_remote_transmission is True


def test_dashboard_alpha_gateway_preserves_the_local_conversation_identity() -> None:
    gateway = CapturingGateway()
    handle_dashboard_alpha_intent(
        gateway,
        _intent(payload={"message": "Akkor nyisd meg.", "mode": "write", "conversation_id": "dashboard-session-0001"}),
    )

    assert gateway.requests[0].conversation_id == "dashboard-session-0001"


@pytest.mark.parametrize(
    "mode, expected",
    [
        ("write", UserCommunicationMode.WRITE),
        ("dictate", UserCommunicationMode.DICTATE),
        ("conversation", UserCommunicationMode.CONVERSATION),
    ],
)
def test_dashboard_alpha_gateway_preserves_the_communication_mode(mode, expected) -> None:
    gateway = CapturingGateway()
    handle_dashboard_alpha_intent(
        gateway,
        _intent(payload={"message": "Hangpróba", "mode": mode}),
    )

    assert gateway.requests[0].communication_mode is expected


def test_dashboard_alpha_gateway_marks_provider_assistance_without_exposing_diagnostics() -> None:
    gateway = CapturingGateway(
        {
            "provider_id": "openai",
            "model": "gpt-5.6-sol",
            "content_origin": "ai_generated",
            "verified_core_context": {"private": "must-not-cross"},
        }
    )
    result = handle_dashboard_alpha_intent(gateway, _intent())

    assert result["response_origin"] == "provider_assisted"
    assert result["provider_id"] == "openai"
    assert result["model"] == "gpt-5.6-sol"
    assert "diagnostic" not in result


@pytest.mark.parametrize(
    "name,target",
    [
        ("navigation.surface.open", "widget"),
        ("navigation.surface.open", "dashboard"),
        ("window.open", "tasks"),
        ("window.close", "settings"),
        ("window.minimize", "conversation"),
        ("window.restore", "approvals"),
        ("communication.mode.write", "communication"),
        ("communication.mode.dictate", "communication"),
        ("communication.mode.conversation", "communication"),
    ],
)
def test_dashboard_alpha_gateway_returns_bounded_self_interface_instruction(
    name, target
) -> None:
    gateway = CapturingGateway()
    instruction_id = f"dashboard-{name}-{target}"
    result = handle_dashboard_alpha_intent(
        gateway,
        _intent(
            id=instruction_id,
            name=name,
            target=target,
            payload={"source_channel": "conversation"},
        ),
    )

    assert result["schema"] == "dashboard_control_result.v1"
    assert result["status"] == "ready"
    assert result["control"]["target"] == target
    assert result["control"]["instruction_id"] == instruction_id
    assert result["control"]["presentation_only"] is True
    assert result["control"]["grants_authority"] is False
    assert gateway.requests == []


def test_layout_reset_requires_confirmation_and_does_not_execute() -> None:
    result = handle_dashboard_alpha_intent(
        CapturingGateway(),
        _intent(
            id="dashboard-layout-reset-1",
            name="layout.reset",
            target="workspace",
            payload={"source_channel": "write"},
        ),
    )
    assert result["status"] == "confirmation_required"
    assert result["control"]["presentation_only"] is True


@pytest.mark.parametrize(
    "name,target,payload,message",
    [
        ("window.open", "unknown-window", {"source_channel": "write"}, "target"),
        ("window.move", "tasks", {"source_channel": "write"}, "intent"),
        ("window.open", "tasks", {"source_channel": "remote"}, "source channel"),
        ("window.open", "tasks", {"source_channel": "write", "x": 20}, "fields"),
    ],
)
def test_self_interface_control_rejects_unknown_geometry_and_remote_authority(
    name, target, payload, message
) -> None:
    with pytest.raises(ValueError, match=message):
        handle_dashboard_alpha_intent(
            CapturingGateway(), _intent(name=name, target=target, payload=payload)
        )


def test_dashboard_control_outcome_is_correlated_and_single_use() -> None:
    handle_dashboard_alpha_intent(
        CapturingGateway(),
        _intent(
            id="dashboard-control-outcome-1",
            name="window.open",
            target="tasks",
            payload={"source_channel": "dashboard"},
        ),
    )
    payload = {
        "instruction_id": "dashboard-control-outcome-1",
        "intent_name": "window.open",
        "target": "tasks",
        "state": "applied",
        "observed_at": "2026-08-03T12:00:00+02:00",
    }
    outcome = handle_dashboard_control_outcome(payload)
    assert outcome["schema"] == "self_interface_control_outcome.v1"
    assert outcome["state"] == "applied"
    assert outcome["system_operation"] is False
    with pytest.raises(ValueError, match="already consumed"):
        handle_dashboard_control_outcome(payload)


def test_pending_confirmation_cannot_be_reported_as_applied() -> None:
    handle_dashboard_alpha_intent(
        CapturingGateway(),
        _intent(
            id="dashboard-control-confirm-1",
            name="layout.reset",
            target="workspace",
            payload={"source_channel": "write"},
        ),
    )
    with pytest.raises(ValueError, match="cannot be applied"):
        handle_dashboard_control_outcome(
            {
                "instruction_id": "dashboard-control-confirm-1",
                "intent_name": "layout.reset",
                "target": "workspace",
                "state": "applied",
                "observed_at": "2026-08-03T12:00:00+02:00",
            }
        )

    waiting = handle_dashboard_control_outcome(
        {
            "instruction_id": "dashboard-control-confirm-1",
            "intent_name": "layout.reset",
            "target": "workspace",
            "state": "confirmation_required",
            "observed_at": "2026-08-03T12:00:01+02:00",
        }
    )
    assert waiting["state"] == "confirmation_required"

    confirmed = handle_dashboard_control_confirmation(
        {"instruction_id": "dashboard-control-confirm-1"}
    )
    assert confirmed["control"]["status"] == "ready"
    applied = handle_dashboard_control_outcome(
        {
            "instruction_id": "dashboard-control-confirm-1",
            "intent_name": "layout.reset",
            "target": "workspace",
            "state": "applied",
            "observed_at": "2026-08-03T12:00:02+02:00",
        }
    )
    assert applied["state"] == "applied"
    with pytest.raises(ValueError, match="already consumed"):
        handle_dashboard_control_confirmation(
            {"instruction_id": "dashboard-control-confirm-1"}
        )


def test_rejected_confirmation_is_consumed_without_application() -> None:
    result = handle_dashboard_alpha_intent(
        CapturingGateway(),
        {
            "id": "dashboard-control-reject-1",
            "name": "layout.reset",
            "origin": "LIVE",
            "timestamp": "2026-08-03T12:02:00+02:00",
            "target": "workspace",
            "payload": {"source_channel": "dashboard"},
        }
    )
    assert result["control"]["status"] == "confirmation_required"
    rejected = handle_dashboard_control_outcome(
        {
            "instruction_id": "dashboard-control-reject-1",
            "intent_name": "layout.reset",
            "target": "workspace",
            "state": "rejected",
            "observed_at": "2026-08-03T12:02:01+02:00",
            "reason": "The user cancelled the visible confirmation.",
        }
    )
    assert rejected["state"] == "rejected"
    with pytest.raises(ValueError, match="already consumed"):
        handle_dashboard_control_confirmation(
            {"instruction_id": "dashboard-control-reject-1"}
        )


def test_pending_control_status_supports_reconciliation_without_authority() -> None:
    handle_dashboard_alpha_intent(
        CapturingGateway(),
        {
            "id": "dashboard-control-status-1",
            "name": "layout.reset",
            "origin": "LIVE",
            "timestamp": "2026-08-03T12:03:00+02:00",
            "target": "workspace",
            "payload": {"source_channel": "dashboard"},
        },
    )
    pending = handle_dashboard_control_status(
        {"instruction_id": "dashboard-control-status-1"}
    )
    assert pending["status"] == "pending"
    assert pending["remaining_seconds"] > 0
    assert pending["control"]["grants_authority"] is False
    handle_dashboard_control_outcome(
        {
            "instruction_id": "dashboard-control-status-1",
            "intent_name": "layout.reset",
            "target": "workspace",
            "state": "rejected",
            "observed_at": "2026-08-03T12:03:01+02:00",
            "reason": "Reconciliation test cleanup.",
        }
    )
    unavailable = handle_dashboard_control_status(
        {"instruction_id": "dashboard-control-status-1"}
    )
    assert unavailable["status"] == "unavailable"
    assert "control" not in unavailable
