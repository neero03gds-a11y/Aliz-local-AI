"""Narrow Dashboard-to-Core interaction boundary for Developer Alpha."""

from __future__ import annotations

from datetime import datetime
from threading import Lock
from time import monotonic
from types import MappingProxyType
from typing import Any, Mapping

from Core.self_interface_control import (
    SelfInterfaceControlInstruction,
    SelfInterfaceControlService,
)
from Core.self_interface_outcome import (
    SelfInterfaceOutcomeReport,
    SelfInterfaceOutcomeService,
    SelfInterfaceOutcomeState,
)
from Core.user_interaction import (
    UserCommunicationMode,
    UserInteractionKind,
    UserInteractionRequest,
    UserInteractionView,
)
from Interaction.local_cli import InteractionGateway


_MESSAGE_INTENT = "communication.message.submit"
_MESSAGE_TARGETS = frozenset({"communication", "widget"})
_MESSAGE_MODES = frozenset({"write", "dictate", "conversation"})
_MAX_MESSAGE_LENGTH = 32_000
_SELF_INTERFACE_CONTROLS = SelfInterfaceControlService()
_SELF_INTERFACE_OUTCOMES = SelfInterfaceOutcomeService()
_PENDING_CONTROLS: dict[str, tuple[SelfInterfaceControlInstruction, float]] = {}
_PENDING_CONTROLS_LOCK = Lock()
_MAX_PENDING_CONTROLS = 256
_PENDING_CONTROL_TTL_SECONDS = 300.0


def handle_dashboard_alpha_intent(
    gateway: InteractionGateway, payload: Mapping[str, Any]
) -> Mapping[str, object]:
    """Validate one live Dashboard intent and route it to a bounded contract.

    Written communication reaches the existing User Interaction contract.
    A small allow-list of surface, window and communication-mode controls can
    return a Core-validated Presentation instruction.  Security, approval,
    platform, geometry and arbitrary layout intents remain deliberately
    unavailable here.
    """
    _only_fields(payload, {"id", "name", "origin", "timestamp", "target", "payload"})
    intent_id = _required_string(payload, "id", maximum=80)
    name = _required_string(payload, "name", maximum=80)
    origin = _required_string(payload, "origin", maximum=20).casefold()
    timestamp = _timestamp(payload.get("timestamp"))
    target = _required_string(payload, "target", maximum=40)
    intent_payload = payload.get("payload")
    if not isinstance(intent_payload, Mapping):
        raise ValueError("Dashboard intents require an object payload.")
    if origin != "live":
        raise ValueError("Only LIVE Dashboard intents may enter the Core gateway.")
    if name in _SELF_INTERFACE_CONTROLS.supported_intents:
        return _handle_self_interface_control(
            intent_id, name, target, timestamp, intent_payload
        )
    if name != _MESSAGE_INTENT:
        raise ValueError("Unsupported Dashboard Alpha intent.")
    if target not in _MESSAGE_TARGETS:
        raise ValueError("Unsupported Dashboard communication target.")

    _only_fields(
        intent_payload,
        {
            "message",
            "mode",
            "provider_id",
            "model",
            "approve_remote_transmission",
            "conversation_id",
        },
    )
    message = _required_string(intent_payload, "message", maximum=_MAX_MESSAGE_LENGTH)
    mode = _required_string(intent_payload, "mode", maximum=20)
    if mode not in _MESSAGE_MODES:
        raise ValueError("Unsupported Dashboard communication mode.")
    provider_id = _optional_string(intent_payload, "provider_id", maximum=100)
    model = _optional_string(intent_payload, "model", maximum=160)
    approved = intent_payload.get("approve_remote_transmission", False)
    if not isinstance(approved, bool):
        raise ValueError("approve_remote_transmission must be a boolean.")
    conversation_id = _optional_string(intent_payload, "conversation_id", maximum=80)

    request = UserInteractionRequest(
        UserInteractionKind.MESSAGE,
        UserInteractionView.HUMAN,
        source="dashboard_alpha",
        provider_id=provider_id,
        model=model,
        user_text=message,
        approve_remote_transmission=approved,
        conversation_id=conversation_id,
        communication_mode=UserCommunicationMode(mode),
    )
    response = gateway.handle_user_interaction(request)
    response_origin, response_provider, response_model = _response_attribution(
        response.diagnostic
    )
    return MappingProxyType(
        {
            "schema": "dashboard_intent_result.v1",
            "intent_id": intent_id,
            "intent_name": name,
            "received_at": timestamp.isoformat(),
            "request_id": response.request_id,
            "kind": response.kind.value,
            "status": response.status.value,
            "human_message": response.human_message,
            "reason": response.reason,
            "choices": tuple(dict(choice) for choice in response.choices),
            "response_origin": response_origin,
            "provider_id": response_provider,
            "model": response_model,
        }
    )


def _handle_self_interface_control(
    intent_id: str,
    name: str,
    target: str,
    timestamp: datetime,
    payload: Mapping[str, Any],
) -> Mapping[str, object]:
    _only_fields(payload, {"source_channel"})
    source_channel = _required_string(payload, "source_channel", maximum=20)
    instruction = _SELF_INTERFACE_CONTROLS.validate(
        name, target, source_channel=source_channel, instruction_id=intent_id
    )
    with _PENDING_CONTROLS_LOCK:
        _prune_expired_controls()
        if instruction.instruction_id in _PENDING_CONTROLS:
            raise ValueError("A self-interface instruction identity is already pending.")
        if len(_PENDING_CONTROLS) >= _MAX_PENDING_CONTROLS:
            raise RuntimeError("Too many pending self-interface instructions.")
        _PENDING_CONTROLS[instruction.instruction_id] = (
            instruction,
            monotonic() + _PENDING_CONTROL_TTL_SECONDS,
        )
    described = instruction.describe()
    return MappingProxyType(
        {
            "schema": "dashboard_control_result.v1",
            "intent_id": intent_id,
            "intent_name": name,
            "received_at": timestamp.isoformat(),
            "status": described["status"],
            "human_message": described["human_message"],
            "control": dict(described),
        }
    )


def handle_dashboard_control_outcome(payload: Mapping[str, Any]) -> Mapping[str, object]:
    """Consume one exact Presentation outcome and prevent replay."""
    _only_fields(
        payload,
        {"instruction_id", "intent_name", "target", "state", "observed_at", "reason"},
    )
    instruction_id = _required_string(payload, "instruction_id", maximum=80)
    report = SelfInterfaceOutcomeReport(
        instruction_id=instruction_id,
        intent_name=_required_string(payload, "intent_name", maximum=80),
        target=_required_string(payload, "target", maximum=40),
        state=SelfInterfaceOutcomeState(_required_string(payload, "state", maximum=40)),
        observed_at=_timestamp(payload.get("observed_at")),
        reason=_optional_string(payload, "reason", maximum=240),
    )
    with _PENDING_CONTROLS_LOCK:
        _prune_expired_controls()
        pending = _PENDING_CONTROLS.get(instruction_id)
        if pending is None:
            raise ValueError("Unknown or already consumed self-interface instruction.")
        instruction, _expires_at = pending
        outcome = _SELF_INTERFACE_OUTCOMES.accept(instruction, report)
        if report.state is not SelfInterfaceOutcomeState.CONFIRMATION_REQUIRED:
            del _PENDING_CONTROLS[instruction_id]
    return outcome.describe()


def handle_dashboard_control_confirmation(payload: Mapping[str, Any]) -> Mapping[str, object]:
    """Confirm one exact pending UI instruction without widening authority."""
    _only_fields(payload, {"instruction_id"})
    instruction_id = _required_string(payload, "instruction_id", maximum=80)
    with _PENDING_CONTROLS_LOCK:
        _prune_expired_controls()
        pending = _PENDING_CONTROLS.get(instruction_id)
        if pending is None:
            raise ValueError("Unknown, expired or already consumed self-interface instruction.")
        instruction, _expires_at = pending
        confirmed = _SELF_INTERFACE_CONTROLS.confirm(instruction)
        _PENDING_CONTROLS[instruction_id] = (
            confirmed,
            monotonic() + _PENDING_CONTROL_TTL_SECONDS,
        )
    return MappingProxyType(
        {
            "schema": "dashboard_control_result.v1",
            "intent_id": confirmed.instruction_id,
            "intent_name": confirmed.intent_name,
            "status": confirmed.status.value,
            "human_message": confirmed.human_message,
            "control": dict(confirmed.describe()),
        }
    )


def handle_dashboard_control_status(payload: Mapping[str, Any]) -> Mapping[str, object]:
    """Describe one pending UI instruction for Presentation reconciliation."""
    _only_fields(payload, {"instruction_id"})
    instruction_id = _required_string(payload, "instruction_id", maximum=80)
    with _PENDING_CONTROLS_LOCK:
        _prune_expired_controls()
        pending = _PENDING_CONTROLS.get(instruction_id)
        if pending is None:
            return MappingProxyType(
                {
                    "schema": "dashboard_control_status.v1",
                    "instruction_id": instruction_id,
                    "status": "unavailable",
                    "remaining_seconds": 0,
                }
            )
        instruction, expires_at = pending
        return MappingProxyType(
            {
                "schema": "dashboard_control_status.v1",
                "instruction_id": instruction_id,
                "status": "pending",
                "remaining_seconds": max(1, int(expires_at - monotonic())),
                "control": dict(instruction.describe()),
            }
        )


def _prune_expired_controls() -> None:
    now = monotonic()
    expired = [
        instruction_id
        for instruction_id, (_instruction, expires_at) in _PENDING_CONTROLS.items()
        if expires_at <= now
    ]
    for instruction_id in expired:
        del _PENDING_CONTROLS[instruction_id]


def _response_attribution(
    diagnostic: Mapping[str, object],
) -> tuple[str, str | None, str | None]:
    """Expose only presentation-safe provenance, never the diagnostic payload."""
    route = diagnostic.get("route")
    provider_id = diagnostic.get("provider_id")
    model = diagnostic.get("model")
    content_origin = diagnostic.get("content_origin")
    if isinstance(route, str) and route.startswith("core_"):
        return "all_is_one_local", None, None
    if content_origin == "ai_generated" or (
        isinstance(provider_id, str) and provider_id.strip()
    ):
        return (
            "provider_assisted",
            provider_id if isinstance(provider_id, str) else None,
            model if isinstance(model, str) else None,
        )
    return "all_is_one_local", None, None


def _only_fields(payload: Mapping[str, Any], allowed: set[str]) -> None:
    unknown = set(payload) - allowed
    if unknown:
        raise ValueError(f"Unsupported Dashboard intent fields: {', '.join(sorted(unknown))}.")


def _required_string(payload: Mapping[str, Any], key: str, *, maximum: int) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string.")
    value = value.strip()
    if len(value) > maximum:
        raise ValueError(f"{key} is too long.")
    return value


def _optional_string(payload: Mapping[str, Any], key: str, *, maximum: int) -> str | None:
    value = payload.get(key)
    if value is None:
        return None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string when provided.")
    value = value.strip()
    if len(value) > maximum:
        raise ValueError(f"{key} is too long.")
    return value


def _timestamp(value: object) -> datetime:
    if not isinstance(value, str):
        raise ValueError("Dashboard intents require an ISO timestamp.")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as error:
        raise ValueError("Dashboard intent timestamp must be ISO formatted.") from error
    if parsed.tzinfo is None:
        raise ValueError("Dashboard intent timestamp must include a timezone.")
    return parsed
