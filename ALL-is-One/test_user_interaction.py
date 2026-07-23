from __future__ import annotations

from datetime import datetime, timezone
import json
from types import MappingProxyType, SimpleNamespace

from Core.ai_interaction import AIInteractionResponse, ContentOrigin, InteractionStatus
from Core.skill_runtime import SkillResult, SkillStatus
from Core.user_interaction import (
    UserInteractionKind,
    UserInteractionRequest,
    UserInteractionService,
    UserInteractionStatus,
    UserInteractionView,
)
from Interaction.local_cli import LocalCLIAdapter


class FakeCore:
    def __init__(self) -> None:
        self.skill_requests = []
        self.ai_requests = []
        self._interactions = UserInteractionService()

    def handle_user_interaction(self, request):
        return self._interactions.handle(self, request)

    def inspect_self(self):
        return SimpleNamespace(
            created_at=datetime.now(timezone.utc),
            integrity=SimpleNamespace(
                details=MappingProxyType(
                    {
                        "technical_status": "baseline_match",
                        "trust_status": "local",
                        "evidence": (),
                    }
                )
            ),
            runtime_state=SimpleNamespace(
                details=MappingProxyType({"core_state": "ready", "skill_ids": ("system.orientation",)})
            ),
        )

    def run_skill(self, request):
        self.skill_requests.append(request)
        return SkillResult(
            request.id,
            request.skill_id,
            SkillStatus.SUCCESS,
            datetime.now(timezone.utc),
            {"result": "read-only"},
        )

    def interact_ai(self, request):
        self.ai_requests.append(request)
        return AIInteractionResponse(
            request.id,
            request.provider_id,
            request.model,
            request.purpose,
            InteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            "AI output",
            ContentOrigin.AI_GENERATED,
        )

    def is_remote_provider(self, _provider_id: str) -> bool:
        return False


def test_user_interaction_service_uses_only_explicit_core_boundaries() -> None:
    core = FakeCore()
    service = UserInteractionService()

    status = service.handle(core, UserInteractionRequest(UserInteractionKind.STATUS))
    skill = service.handle(core, UserInteractionRequest(UserInteractionKind.SKILL, skill_id="system.orientation"))
    ai = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.AI,
            provider_id="ollama",
            model="test-model",
            user_text="Hello",
        ),
    )

    assert status.status is UserInteractionStatus.SUCCESS
    assert status.diagnostic["integrity"]["technical_status"] == "baseline_match"
    assert skill.human_message == "Skill 'system.orientation' completed."
    assert core.skill_requests[0].skill_id == "system.orientation"
    assert ai.human_message == "AI output"
    assert core.ai_requests[0].provider_id == "ollama"


def test_local_cli_adapter_maps_explicit_commands_to_neutral_requests() -> None:
    core = FakeCore()
    adapter = LocalCLIAdapter()

    status = adapter.execute(core, ("status", "--diagnostic"))
    skill = adapter.execute(core, ("skill", "system.orientation"))
    ai = adapter.execute(core, ("ai", "ollama", "test-model", "Explain AES-GCM", "--purpose", "explain"))

    diagnostic = json.loads(status.output)
    assert status.exit_code == 0
    assert diagnostic["kind"] == "status"
    assert diagnostic["diagnostic"]["integrity"]["trust_status"] == "local"
    assert skill.output == "Skill 'system.orientation' completed."
    assert ai.output == "AI output"
    assert core.ai_requests[0].purpose.value == "explain"


def test_local_cli_adapter_rejects_implicit_or_invalid_commands() -> None:
    result = LocalCLIAdapter().execute(FakeCore(), ("unknown",))

    assert result.exit_code == 2
    assert result.output.startswith("Command error:")
