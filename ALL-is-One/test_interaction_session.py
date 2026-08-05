from __future__ import annotations

from datetime import datetime, timezone
from types import MappingProxyType, SimpleNamespace

from Core.ai_interaction import AIInteractionResponse, ContentOrigin, InteractionStatus
from Core.interaction_session import InteractionSessionError, InteractionSessionService
from Interaction.local_cli import LocalCLIAdapter


class FakeSessionCore:
    def __init__(self) -> None:
        self.requests = []
        self.runtime = SimpleNamespace(constitution=SimpleNamespace(version="1.0"))

    def inspect_self(self):
        return SimpleNamespace(
            integrity=SimpleNamespace(
                details=MappingProxyType({"technical_status": "baseline_match", "trust_status": "local"})
            ),
            runtime_state=SimpleNamespace(details=MappingProxyType({"core_state": "ready"})),
            configuration=SimpleNamespace(details=MappingProxyType({"local_ollama_enabled": True})),
        )

    def interact_ai(self, request):
        self.requests.append(request)
        return AIInteractionResponse(
            request.id,
            request.provider_id,
            request.model,
            request.purpose,
            InteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            "Provider contribution",
            ContentOrigin.AI_GENERATED,
        )


class FakeSessionGateway(FakeSessionCore):
    def __init__(self) -> None:
        super().__init__()
        self.service = InteractionSessionService()

    def open_interaction_session(self, *, provider_id: str, model: str, source: str):
        return self.service.open(self, provider_id=provider_id, model=model, source=source)

    def continue_interaction_session(self, session_id: str, user_message: str):
        return self.service.respond(self, session_id, user_message)

    def close_interaction_session(self, session_id: str):
        return self.service.close(session_id)


class UnavailableSessionCore(FakeSessionCore):
    def interact_ai(self, request):
        return AIInteractionResponse(
            request.id,
            request.provider_id,
            request.model,
            request.purpose,
            InteractionStatus.PROVIDER_UNAVAILABLE,
            datetime.now(timezone.utc),
            reason="provider_unavailable",
        )


def test_session_introduction_is_core_authored_and_response_is_provider_attributed() -> None:
    core = FakeSessionCore()
    service = InteractionSessionService()

    opening = service.open(core, provider_id="ollama", model="gemma3:4b", source="test")
    turn = service.respond(core, opening.session_id, "Szia")

    assert opening.human_message.startswith("Mi vagyunk az ALL-is-One.")
    assert opening.diagnostic["memory"] == "not_persisted"
    assert "ALL-is-One · ollama/gemma3:4b közreműködésével" in turn.human_message
    assert "system_id: ALL-is-One" in core.requests[0].user_text
    assert "constitution_version: 1.0" in core.requests[0].user_text
    assert "data_route: local_loopback" in core.requests[0].user_text
    assert "unified ALL-is-One system voice" in core.requests[0].user_text
    assert "Core retains system authority" in core.requests[0].user_text
    assert "User: Szia" in core.requests[0].user_text


def test_session_close_discards_the_ephemeral_context() -> None:
    core = FakeSessionCore()
    service = InteractionSessionService()
    opening = service.open(core, provider_id="ollama", model="gemma3:4b", source="test")
    service.respond(core, opening.session_id, "Szia")

    summary = service.close(opening.session_id)

    assert summary.message_count == 2
    try:
        service.respond(core, opening.session_id, "Még itt vagy?")
    except InteractionSessionError:
        pass
    else:
        raise AssertionError("A closed session must not retain its context.")


def test_session_reports_an_unavailable_provider_without_retaining_a_message() -> None:
    core = UnavailableSessionCore()
    service = InteractionSessionService()
    opening = service.open(core, provider_id="ollama", model="gemma3:4b", source="test")

    turn = service.respond(core, opening.session_id, "Szia")

    assert turn.message_count == 0
    assert turn.human_message == "AI request failed: provider_unavailable."


def test_local_cli_session_uses_the_core_session_gateway_only() -> None:
    gateway = FakeSessionGateway()
    inputs = iter(("Szia", "/exit"))
    outputs = []

    result = LocalCLIAdapter().run_session(
        gateway,
        ("ollama", "gemma3:4b", "--diagnostic"),
        read_input=lambda _prompt: next(inputs),
        write_output=outputs.append,
    )

    assert result.exit_code == 0
    assert outputs[0].startswith("Mi vagyunk az ALL-is-One.")
    assert any("ALL-is-One · ollama/gemma3:4b közreműködésével" in output for output in outputs)
    assert outputs[-1] == "ALL-is-One session closed. Temporary messages discarded: 2."
