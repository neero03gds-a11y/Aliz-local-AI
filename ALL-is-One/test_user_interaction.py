from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
import json
from types import MappingProxyType, SimpleNamespace

from Core.ai_interaction import AIInteractionResponse, ContentOrigin, InteractionStatus
from Core.remote_provider_security import RemoteDataClass
from Core.skill_runtime import SkillResult, SkillStatus
from Core.task_context import (
    TaskContextFact,
    TaskContextPack,
    TaskContextReviewService,
    TaskContextScope,
)
from Core.user_interaction import (
    UserInteractionKind,
    UserInteractionRequest,
    UserInteractionService,
    UserInteractionStatus,
    UserInteractionView,
)
from Core.user_vocabulary import UserVocabularyService, VocabularyTargetKind
from Core.verified_core_context import VerifiedCoreContext
from Interaction.local_cli import LocalCLIAdapter
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


class FakeCore:
    def __init__(self) -> None:
        self.skill_requests = []
        self.ai_requests = []
        self._interactions = UserInteractionService()
        self._vocabulary = UserVocabularyService()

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

    def build_verified_core_context(self, provider_id: str, model: str):
        return VerifiedCoreContext(
            "ALL-is-One",
            "Core-governed digital assistant system",
            "v1.0",
            "Core governs system authority.",
            provider_id,
            model,
            "local",
            "not_shared",
            "not_shared",
            "one_turn_not_persisted",
        )

    def interact_ai(self, request, **_kwargs):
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

    def describe_integrations(self):
        return (
            {
                "integration_id": "macos.visual_use",
                "platform": "macOS",
                "label": "macOS Finder és alkalmazásmegnyitás",
                "operation_ids": ("macos.finder.reveal",),
                "visible_execution": True,
            },
        )

    def search_local_resources(self, name_query: str, *, maximum_results: int = 20, kind=None):
        assert maximum_results == 10
        assert name_query == "ALL-is-One_Project"
        assert kind is LocalResourceKind.DIRECTORY
        return (
            LocalResourceCandidate(
                "ALL-is-One_Project",
                "/Users/example/ALL-is-One_Project",
                "ALL-is-One_Project",
                LocalResourceKind.DIRECTORY,
            ),
        )

    def find_known_applications(self, name_query: str, *, maximum_results: int = 10):
        assert maximum_results == 10
        if name_query == "Visual Studio Code":
            return ({"name": "Code", "path": "/Applications/Visual Studio Code.app"},)
        if name_query.casefold() == "calendar":
            return ({"name": "Calendar", "path": "/Applications/Calendar.app"},)
        return ()

    def teach_user_vocabulary_alias(self, alias: str, canonical_name: str, target_kind):
        applications = self.find_known_applications(canonical_name)
        if not applications:
            raise ValueError("unknown application")
        return self._vocabulary.teach(alias, applications[0]["name"], target_kind)

    def resolve_user_vocabulary_alias(self, alias: str, target_kind):
        return self._vocabulary.resolve(alias, target_kind)

    def describe_user_vocabulary(self, target_kind=None):
        return self._vocabulary.list(target_kind)

    def describe_known_applications(self, *, maximum_results: int = 30):
        assert maximum_results == 30
        return ({"name": "Code"}, {"name": "Naptár"})

    def describe_shortcuts(self, *, maximum_results: int = 50):
        assert maximum_results == 50
        return ("Daily review", "Open calendar")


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
    assert "Verified ALL-is-One Core Context" in core.ai_requests[0].user_text
    assert "User request:\nHello" in core.ai_requests[0].user_text
    assert ai.diagnostic["verified_core_context"]["system_facts"]["host_system"] == "ALL-is-One"

    integrations = service.handle(
        core,
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Milyen integrációk érhetők el?"),
    )
    assert integrations.status is UserInteractionStatus.SUCCESS
    assert integrations.diagnostic["route"] == "core_integration_catalog"
    assert "macOS Finder" in integrations.human_message
    assert len(core.ai_requests) == 1


def test_explicit_user_vocabulary_alias_is_local_and_reused_for_application_lookup() -> None:
    core = FakeCore()
    service = UserInteractionService()

    taught = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Tanuld meg, hogy naptár = Calendar",
        ),
    )
    opened = service.handle(
        core,
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Nyisd meg a Naptárat."),
    )
    listed = service.handle(
        core,
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Milyen elnevezéseket tanultál?"),
    )

    assert taught.status is UserInteractionStatus.SUCCESS
    assert taught.diagnostic["retention"] == "until_deleted"
    assert "naptár” = „Calendar" in taught.human_message
    assert opened.diagnostic["user_vocabulary_alias"] == "naptár"
    assert opened.choices[0]["application_name"] == "Calendar"
    assert "naptár” = „Calendar" in listed.human_message


def test_shortcuts_catalog_is_read_only_core_information() -> None:
    response = UserInteractionService().handle(
        FakeCore(),
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Milyen Shortcuts vannak elérhetőek?"),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_shortcuts_catalog"
    assert response.diagnostic["execution"] == "not_implemented"
    assert "Daily review" in response.human_message


def test_user_vocabulary_rejects_an_unverified_canonical_application() -> None:
    response = UserInteractionService().handle(
        FakeCore(),
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Tanuld meg, hogy naptár = Nemlétező"),
    )

    assert response.status is UserInteractionStatus.FAILED
    assert response.diagnostic["route"] == "core_user_vocabulary_teach"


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


def test_remote_ai_request_declares_verified_core_context_for_matching_consent() -> None:
    class RemoteFakeCore(FakeCore):
        def __init__(self) -> None:
            super().__init__()
            self.remote_summary = None
            self.remote_approval = None

        def is_remote_provider(self, _provider_id: str) -> bool:
            return True

        def build_verified_core_context(self, provider_id: str, model: str):
            return replace(super().build_verified_core_context(provider_id, model), data_route="remote")

        def interact_ai(self, request, *, remote_summary=None, remote_approval=None):
            self.ai_requests.append(request)
            self.remote_summary = remote_summary
            self.remote_approval = remote_approval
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

    core = RemoteFakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.AI,
            provider_id="openai",
            model="test-model",
            user_text="Who is ALL-is-One?",
            approve_remote_transmission=True,
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert core.remote_summary is not None
    assert core.remote_summary.data_classes == frozenset(
        {RemoteDataClass.USER_MESSAGE, RemoteDataClass.VERIFIED_SESSION_CONTEXT}
    )
    assert core.remote_approval is not None
    assert core.remote_approval.permitted_data == core.remote_summary.data_classes
    assert response.diagnostic["verified_core_context"]["session_facts"]["data_route"] == "remote"


def test_ai_request_can_consume_one_exact_reviewed_task_context_pack() -> None:
    class ContextFakeCore(FakeCore):
        def __init__(self) -> None:
            super().__init__()
            self.review_service = TaskContextReviewService()

        def approve_task_context_review(self, review_id: str, *, provider_id: str, model: str):
            return self.review_service.approve(review_id, provider_id=provider_id, model=model)

    core = ContextFakeCore()
    pack = TaskContextPack(
        "workspace_orientation_summary",
        (TaskContextFact("workspace_name", "Example", "test", TaskContextScope.WORKSPACE),),
    )
    review = core.review_service.prepare(pack, provider_id="ollama", model="test-model")
    request = UserInteractionRequest(
        UserInteractionKind.AI,
        provider_id="ollama",
        model="test-model",
        user_text="Summarize this project.",
        task_context_review_id=review.review_id,
    )

    response = UserInteractionService().handle(core, request)
    assert response.status is UserInteractionStatus.SUCCESS
    assert "Verified Task Context" in core.ai_requests[-1].user_text
    assert "workspace_name" in core.ai_requests[-1].user_text
    assert response.diagnostic["task_context_review"]["provider_id"] == "ollama"
    assert response.diagnostic["task_context_review_consumed"] is True
    assert response.human_message.startswith("Az ellenőrzött Workspace Context Pack")

    reused = UserInteractionService().handle(core, request)
    assert reused.status is UserInteractionStatus.FAILED
    assert reused.reason == "already_consumed"


def test_remote_context_review_is_not_consumed_without_explicit_transmission_consent() -> None:
    class RemoteContextCore(FakeCore):
        def __init__(self) -> None:
            super().__init__()
            self.review_service = TaskContextReviewService()

        def is_remote_provider(self, _provider_id: str) -> bool:
            return True

        def approve_task_context_review(self, review_id: str, *, provider_id: str, model: str):
            return self.review_service.approve(review_id, provider_id=provider_id, model=model)

    core = RemoteContextCore()
    pack = TaskContextPack(
        "workspace_orientation_summary",
        (TaskContextFact("workspace_name", "Example", "test", TaskContextScope.WORKSPACE),),
    )
    review = core.review_service.prepare(pack, provider_id="openai", model="test-model")
    request = UserInteractionRequest(
        UserInteractionKind.AI,
        provider_id="openai",
        model="test-model",
        user_text="Summarize this project.",
        task_context_review_id=review.review_id,
    )

    denied = UserInteractionService().handle(core, request)
    assert denied.status is UserInteractionStatus.FAILED
    assert denied.reason == "remote_transmission_denied"
    assert denied.diagnostic["task_context_review_consumed"] is False

    permitted = UserInteractionService().handle(
        core,
        replace(request, approve_remote_transmission=True),
    )
    assert permitted.status is UserInteractionStatus.SUCCESS
    assert "Verified Task Context" in core.ai_requests[-1].user_text


def test_local_cli_adapter_rejects_implicit_or_invalid_commands() -> None:
    result = LocalCLIAdapter().execute(FakeCore(), ("unknown",))

    assert result.exit_code == 2
    assert result.output.startswith("Command error:")


def test_developer_workflow_maps_hungarian_project_alias_before_platform_lookup() -> None:
    class AliasCore(FakeCore):
        def search_local_resources(self, name_query: str, *, maximum_results: int = 20, kind=None):
            assert name_query == "ALL-is-One_project"
            assert maximum_results == 10
            assert kind is LocalResourceKind.DIRECTORY
            return (
                LocalResourceCandidate(
                    "ALL-is-One_Project",
                    "/Users/example/ALL-is-One_Project",
                    "ALL-is-One_Project",
                    LocalResourceKind.DIRECTORY,
                ),
            )

    response = UserInteractionService().handle(
        AliasCore(),
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="nyisd meg az ALL-is-One_projekt mappát VS Code-ban",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["lookup_query"] == "ALL-is-One_project"
    assert response.choices[0]["kind"] == "macos.application.open_document"


def test_local_resource_search_suggests_similar_local_name_without_auto_execution() -> None:
    class SimilarCore(FakeCore):
        def search_local_resources(self, name_query: str, *, maximum_results: int = 20, kind=None):
            assert kind is LocalResourceKind.DIRECTORY
            if name_query == "all-is-one-projct":
                return ()
            if name_query == "projct":
                return (
                    LocalResourceCandidate(
                        "ALL-is-One_Project",
                        "/Users/example/ALL-is-One_Project",
                        "ALL-is-One_Project",
                        LocalResourceKind.DIRECTORY,
                    ),
                )
            return ()

    response = UserInteractionService().handle(
        SimilarCore(),
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="nyisd meg az ALL-is-One_projct mappát",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["candidate_match"] == "similar"
    assert "Nem találtam pontos helyi nevet" in response.human_message
    assert response.choices[0]["auto_execute"] == "false"


def test_core_query_router_uses_verified_skill_without_calling_ai() -> None:
    class CoreQueryFake(FakeCore):
        def run_skill(self, request):
            self.skill_requests.append(request)
            return SkillResult(
                request.id,
                request.skill_id,
                SkillStatus.SUCCESS,
                datetime.now(timezone.utc),
                {"human_summary": "Verified capability summary."},
            )

    core = CoreQueryFake()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.AI,
            provider_id="openai",
            model="test-model",
            user_text="Milyen képességei vannak az ALL-is-One rendszernek?",
            approve_remote_transmission=True,
        ),
    )

    assert response.human_message == "Verified capability summary."
    assert response.diagnostic["route"] == "core_system_orientation"
    assert core.skill_requests[0].skill_id == "system.orientation"
    assert core.ai_requests == []


def test_message_routes_a_local_resource_request_without_ai_or_provider() -> None:
    core = FakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Keresd meg az ALL-is-One_Project mappát.",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert "Egy helyi mappát találtam" in response.human_message
    assert "nem nyitottam meg" in response.human_message.casefold()
    assert response.diagnostic["route"] == "core_local_resource_search"
    assert response.choices[0]["target_path"] == "/Users/example/ALL-is-One_Project"
    assert response.choices[0]["kind"] == "macos.finder.reveal"
    assert core.ai_requests == []


def test_message_routes_a_natural_reveal_request_without_ai_or_automatic_execution() -> None:
    core = FakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Nyisd meg az ALL-is-One_Project mappát.",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert "kérésed alapján megmutatom" in response.human_message
    assert response.diagnostic["route"] == "core_local_resource_reveal"
    assert response.diagnostic["intent"] == "reveal"
    assert response.choices[0]["target_path"] == "/Users/example/ALL-is-One_Project"
    assert core.ai_requests == []


def test_message_prepares_a_developer_project_workflow_without_ai_or_execution() -> None:
    core = FakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Nyisd meg az ALL-is-One_Project projektet VS Code-ban.",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_developer_project_workflow"
    assert response.diagnostic["application"]["name"] == "Code"
    assert [choice["kind"] for choice in response.choices] == [
        "macos.application.open_document",
        "workspace.project.orientation",
    ]
    assert response.choices[0]["target_path"] == "/Users/example/ALL-is-One_Project"
    assert response.choices[0]["application_path"] == "/Applications/Visual Studio Code.app"
    assert response.choices[0]["auto_execute"] == "true"
    assert response.choices[1]["suggestion"] == "true"
    assert core.ai_requests == []
    assert core.skill_requests == []


def test_developer_project_parser_accepts_a_natural_folder_request_for_vscode() -> None:
    assert UserInteractionService._developer_project_request(
        "Nyisd meg az ALL-is-One mappát VS Code-ban."
    ) == ("ALL-is-One", "open_in_vscode")


def test_message_prepares_a_platform_discovered_application_open_without_ai() -> None:
    class ApplicationCore(FakeCore):
        def find_known_applications(self, name_query: str, *, maximum_results: int = 10):
            assert name_query == "naptár"
            assert maximum_results == 10
            return ({"name": "Naptár", "path": "/System/Applications/Calendar.app"},)

    core = ApplicationCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Nyisd meg a Naptárat."),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_application_launch"
    assert response.choices == (
        {
            "kind": "macos.application.open",
            "label": "Alkalmazás megnyitása — Naptár",
            "application_path": "/System/Applications/Calendar.app",
            "application_name": "Naptár",
            "auto_execute": "true",
        },
    )
    assert core.ai_requests == []


def test_message_routes_a_polite_finder_open_request_to_the_local_core() -> None:
    class ApplicationCore(FakeCore):
        def find_known_applications(self, name_query: str, *, maximum_results: int = 10):
            assert name_query == "finder"
            assert maximum_results == 10
            return ({"name": "Finder", "path": "/System/Library/CoreServices/Finder.app"},)

    core = ApplicationCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Meg tudod nyitni a Finder?",
            provider_id="openai",
            model="gpt-test",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_application_launch"
    assert response.choices[0]["application_name"] == "Finder"
    assert response.choices[0]["auto_execute"] == "true"
    assert core.ai_requests == []


def test_message_lists_openable_platform_applications_without_ai() -> None:
    core = FakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Milyen alkalmazásokat tudsz megnyitni?",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_openable_application_list"
    assert response.diagnostic["applications"] == ({"name": "Code"}, {"name": "Naptár"})
    assert "Naptár" in response.human_message
    assert core.ai_requests == []


def test_application_launch_parser_rejects_resource_and_developer_requests() -> None:
    parser = UserInteractionService._application_launch_request
    assert parser("Nyisd meg a Naptárat.") == "naptár"
    assert parser("Indítsd el a Naptár alkalmazást.") == "naptár"
    assert parser("Szia. Nyisd meg a Naptárat.") == "naptár"
    assert parser("Meg tudod nyitni a Finder?") == "finder"
    assert parser("Kérlek nyisd meg a Findert.") == "finder"
    assert parser("Nyisd meg az ALL-is-One mappát.") is None
    assert parser("Nyisd meg az ALL-is-One mappát VS Code-ban.") is None
    assert UserInteractionService._developer_project_request(
        "Nyisd meg VS Code-ban az ALL-is-One mappát"
    ) == ("ALL-is-One", "open_in_vscode")


def test_temporary_local_reference_resolves_a_safe_vscode_follow_up() -> None:
    core = FakeCore()
    service = UserInteractionService()
    conversation_id = "browser-local-0001"

    first = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Keresd meg az ALL-is-One_Project mappát.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )
    follow_up = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="És ezt nyisd meg VS Code-ban.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )

    assert first.status is UserInteractionStatus.SUCCESS
    assert follow_up.status is UserInteractionStatus.SUCCESS
    assert follow_up.diagnostic["name_query"] == "ALL-is-One_Project"
    assert follow_up.diagnostic["conversation_reference"] == {
        "used": True,
        "source": "temporary_local_reference",
    }
    assert follow_up.choices[0]["kind"] == "macos.application.open_document"


def test_temporary_reference_does_not_cross_interaction_sources() -> None:
    core = FakeCore()
    service = UserInteractionService()
    conversation_id = "browser-local-0002"
    service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Keresd meg az ALL-is-One_Project mappát.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )

    follow_up = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Nyisd meg ezt VS Code-ban.",
            source="local_cli",
            conversation_id=conversation_id,
        ),
    )

    assert follow_up.reason == "temporary_reference_not_available"
    assert follow_up.diagnostic["conversation_reference"] == {
        "used": False,
        "reason": "no_local_reference",
    }


def test_temporary_local_reference_can_switch_a_project_follow_up_to_finder() -> None:
    core = FakeCore()
    service = UserInteractionService()
    conversation_id = "browser-local-0004"
    service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Nyisd meg az ALL-is-One_Project mappát VS Code-ban.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )

    follow_up = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Inkább a Finderben.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )

    assert follow_up.status is UserInteractionStatus.SUCCESS
    assert follow_up.human_message.startswith("Rendben, a korábbi helyi keresést Finder-jelöltekkel")
    assert follow_up.diagnostic["conversation_reference"]["used"] is True
    assert follow_up.choices[0]["kind"] == "macos.finder.reveal"


def test_finder_destination_is_not_treated_as_part_of_the_folder_name() -> None:
    parser = UserInteractionService._resource_request
    assert parser("Nyisd meg az ALL-is-One mappát Finderben.") == (
        "ALL-is-One",
        "reveal",
    )
    assert parser("A Finder nyisd meg a Szuverén Nemzetek Civilizációja mappát.") == (
        "Szuverén Nemzetek Civilizációja",
        "reveal",
    )
    assert parser("Finderben keresd meg a Szuverén Nemzetek Civilizációja mappát.") == (
        "Szuverén Nemzetek Civilizációja",
        "search",
    )


def test_temporary_local_reference_accepts_finder_first_follow_up_wording() -> None:
    core = FakeCore()
    service = UserInteractionService()
    conversation_id = "browser-local-0005"
    service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Nyisd meg az ALL-is-One_Project mappát VS Code-ban.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )

    follow_up = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Inkább Finder-ben nyisd meg.",
            source="local_web",
            conversation_id=conversation_id,
        ),
    )

    assert follow_up.status is UserInteractionStatus.SUCCESS
    assert follow_up.choices[0]["kind"] == "macos.finder.reveal"


def test_workspace_orientation_renders_verified_hungarian_facts() -> None:
    class WorkspaceFakeCore(FakeCore):
        def run_skill(self, request):
            self.skill_requests.append(request)
            return SkillResult(
                request.id,
                request.skill_id,
                SkillStatus.SUCCESS,
                datetime.now(timezone.utc),
                {
                    "workspace": "/Users/example/ALL-is-One_Project",
                    "repository": {"detected": True, "branch": "main", "clean": True, "changed_entries": 0},
                    "files_scanned": 120,
                    "directories_scanned": 15,
                    "documents": ("README.md",),
                    "potential_entry_points": ("main.py",),
                },
            )

    core = WorkspaceFakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.SKILL,
            skill_id="workspace.project_orientation",
            skill_parameters={"workspace": "/Users/example/ALL-is-One_Project"},
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert "Projektáttekintés" in response.human_message
    assert "Git: main; tiszta munkakönyvtár" in response.human_message
    assert core.ai_requests == []


def test_ai_assisted_intent_translation_returns_to_verified_local_project_workflow() -> None:
    class IntentFakeCore(FakeCore):
        def interact_ai(self, request, **_kwargs):
            self.ai_requests.append(request)
            return AIInteractionResponse(
                request.id,
                request.provider_id,
                request.model,
                request.purpose,
                InteractionStatus.SUCCESS,
                datetime.now(timezone.utc),
                '{"intent":"open_in_vscode","target_name":"ALL-is-One_Project"}',
                ContentOrigin.AI_GENERATED,
            )

    core = IntentFakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            provider_id="ollama",
            model="test-model",
            user_text="Legyen nyitva VS Code-ban az ALL-is-One_Project mappa.",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_ai_assisted_local_intent"
    assert response.diagnostic["intent_translation"]["intent"] == "open_in_vscode"
    assert response.choices[0]["target_path"] == "/Users/example/ALL-is-One_Project"
    assert core.ai_requests[0].purpose.value == "analyze"


def test_ai_assisted_intent_translation_returns_to_local_finder_workflow() -> None:
    class FinderIntentFakeCore(FakeCore):
        def interact_ai(self, request, **_kwargs):
            self.ai_requests.append(request)
            return AIInteractionResponse(
                request.id, request.provider_id, request.model, request.purpose,
                InteractionStatus.SUCCESS, datetime.now(timezone.utc),
                '{"intent":"reveal_in_finder","target_name":"ALL-is-One_Project"}',
                ContentOrigin.AI_GENERATED,
            )

    core = FinderIntentFakeCore()
    service = UserInteractionService()
    conversation_id = "dashboard-finder-0001"
    response = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            provider_id="ollama",
            model="test-model",
            user_text="Szia! Kérlek mutasd meg az ALL-is-One_Project mappát.",
            source="dashboard_alpha",
            conversation_id=conversation_id,
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_ai_assisted_local_intent"
    assert response.diagnostic["intent_translation"]["intent"] == "reveal_in_finder"
    assert response.choices[0]["kind"] == "macos.finder.reveal"
    assert response.choices[0]["auto_execute"] == "true"

    follow_up = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            user_text="Rendben, akkor mutasd meg a Finderben.",
            source="dashboard_alpha",
            conversation_id=conversation_id,
        ),
    )
    assert follow_up.status is UserInteractionStatus.SUCCESS
    assert follow_up.diagnostic["conversation_reference"]["used"] is True
    assert follow_up.choices[0]["kind"] == "macos.finder.reveal"


def test_ai_assisted_intent_translation_can_map_to_a_verified_application() -> None:
    class ApplicationIntentFakeCore(FakeCore):
        def describe_known_applications(self, *, maximum_results: int = 30):
            assert maximum_results == 30
            return ({"name": "Calendar"}, {"name": "Code"})

        def find_known_applications(self, name_query: str, *, maximum_results: int = 10):
            assert maximum_results == 10
            if name_query == "naptár":
                return ()
            assert name_query == "Calendar"
            return ({"name": "Calendar", "path": "/System/Applications/Calendar.app"},)

        def interact_ai(self, request, **_kwargs):
            self.ai_requests.append(request)
            return AIInteractionResponse(
                request.id, request.provider_id, request.model, request.purpose,
                InteractionStatus.SUCCESS, datetime.now(timezone.utc),
                '{"intent":"open_application","target_name":"Calendar"}',
                ContentOrigin.AI_GENERATED,
            )

    core = ApplicationIntentFakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            provider_id="ollama",
            model="test-model",
            user_text="Szia. Nyisd meg a Naptárat.",
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert response.diagnostic["route"] == "core_ai_assisted_local_intent"
    assert response.diagnostic["intent_translation"]["intent"] == "open_application"
    assert response.choices[0]["application_name"] == "Calendar"
    assert "Calendar" in core.ai_requests[0].user_text
    assert "/System/Applications/Calendar.app" not in core.ai_requests[0].user_text


def test_conversation_follow_up_uses_temporary_history_to_open_the_named_application() -> None:
    class ConversationApplicationCore(FakeCore):
        def describe_known_applications(self, *, maximum_results: int = 30):
            assert maximum_results == 30
            return ({"name": "Calendar"},)

        def find_known_applications(self, name_query: str, *, maximum_results: int = 10):
            assert name_query == "Calendar"
            return ({"name": "Calendar", "path": "/System/Applications/Calendar.app"},)

        def interact_ai(self, request, **_kwargs):
            self.ai_requests.append(request)
            content = (
                '{"intent":"open_application","target_name":"Calendar"}'
                if request.purpose.value == "analyze"
                else "Rendben — mit szeretnél a naptárral kapcsolatban?"
            )
            return AIInteractionResponse(
                request.id, request.provider_id, request.model, request.purpose,
                InteractionStatus.SUCCESS, datetime.now(timezone.utc), content,
                ContentOrigin.AI_GENERATED,
            )

    core = ConversationApplicationCore()
    service = UserInteractionService()
    conversation_id = "dashboard-session-0002"
    first = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE, provider_id="ollama", model="test-model",
            user_text="A naptárral szeretnék dolgozni.", conversation_id=conversation_id,
        ),
    )
    second = service.handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE, provider_id="ollama", model="test-model",
            user_text="Akkor nyisd meg.", conversation_id=conversation_id,
        ),
    )

    assert "mit szeretnél" in first.human_message
    assert second.diagnostic["route"] == "core_ai_assisted_local_intent"
    assert second.choices[0]["application_name"] == "Calendar"
    assert "A naptárral szeretnék dolgozni." in core.ai_requests[-1].user_text


def test_remote_application_translation_declares_verified_platform_context() -> None:
    class RemoteApplicationIntentFakeCore(FakeCore):
        def __init__(self) -> None:
            super().__init__()
            self.remote_summary = None
            self.remote_approval = None

        def is_remote_provider(self, _provider_id: str) -> bool:
            return True

        def describe_known_applications(self, *, maximum_results: int = 30):
            assert maximum_results == 30
            return ({"name": "Calendar"},)

        def find_known_applications(self, name_query: str, *, maximum_results: int = 10):
            if name_query == "naptár":
                return ()
            assert name_query == "Calendar"
            return ({"name": "Calendar", "path": "/System/Applications/Calendar.app"},)

        def interact_ai(self, request, *, remote_summary=None, remote_approval=None):
            self.ai_requests.append(request)
            self.remote_summary = remote_summary
            self.remote_approval = remote_approval
            return AIInteractionResponse(
                request.id, request.provider_id, request.model, request.purpose,
                InteractionStatus.SUCCESS, datetime.now(timezone.utc),
                '{"intent":"open_application","target_name":"Calendar"}',
                ContentOrigin.AI_GENERATED,
            )

    core = RemoteApplicationIntentFakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(
            UserInteractionKind.MESSAGE,
            provider_id="openai",
            model="test-model",
            user_text="Nyisd meg a Naptárat.",
            approve_remote_transmission=True,
        ),
    )

    assert response.status is UserInteractionStatus.SUCCESS
    assert core.remote_summary is not None
    assert core.remote_summary.data_classes == frozenset(
        {
            RemoteDataClass.USER_MESSAGE,
            RemoteDataClass.VERIFIED_SESSION_CONTEXT,
            RemoteDataClass.VERIFIED_PLATFORM_CONTEXT,
        }
    )
    assert core.remote_approval is not None


def test_ai_assisted_intent_gate_accepts_hungarian_accusative_folder_wording() -> None:
    assert UserInteractionService._may_describe_local_project_action(
        "kérlek nyisd meg az ALL-is-One mappát VS Code-ban"
    )


def test_message_requires_a_provider_only_when_no_verified_local_route_exists() -> None:
    core = FakeCore()
    response = UserInteractionService().handle(
        core,
        UserInteractionRequest(UserInteractionKind.MESSAGE, user_text="Szia, ki vagy?"),
    )

    assert response.status is UserInteractionStatus.FAILED
    assert response.reason == "provider_and_model_required"
    assert core.ai_requests == []


def test_local_resource_parser_accepts_common_search_and_reveal_folder_wording() -> None:
    parser = UserInteractionService._resource_request

    assert parser("ALL-is-One nevű mappát találsz?") == ("ALL-is-One", "search")
    assert parser("keresd meg az ALL-is-One nevű mappát") == ("ALL-is-One", "search")
    assert parser("ALL-is-One nevű mappát kered meg") == ("ALL-is-One", "search")
    assert parser("nyisd meg az ALL-is-One nevű mappát") == ("ALL-is-One", "reveal")
    assert parser("mutasd meg az ALL-is-One mappát") == ("ALL-is-One", "reveal")


def test_local_resource_parser_preserves_requested_file_or_folder_kind() -> None:
    kind = UserInteractionService._requested_resource_kind

    assert kind("Keresd meg az ALL-is-One mappát") is LocalResourceKind.DIRECTORY
    assert kind("Keresd meg az all-is-one fájlt") is LocalResourceKind.FILE
    assert kind("Keresd meg az all-is-one elemet") is None
