"""Surface-neutral user interaction contract owned by the Core boundary."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from difflib import SequenceMatcher
from enum import StrEnum
import re
from threading import RLock
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping
from uuid import uuid4

from Core.ai_interaction import AIInteractionRequest, InteractionPurpose, InteractionStatus
from Core.intent_translation import AIIntentTranslator, LocalIntentKind
from Core.provider_operating_contract import ProviderConversationMode
from Core.remote_provider_security import (
    RemoteDataClass,
    RemoteRequestSummary,
    RemoteTransmissionApproval,
)
from Core.skill_runtime import SkillRequest, SkillStatus
from Core.user_vocabulary import VocabularyTargetKind
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind

if TYPE_CHECKING:
    from Core.core import Core


class UserInteractionKind(StrEnum):
    STATUS = "status"
    SKILL = "skill"
    AI = "ai"
    MESSAGE = "message"


class UserInteractionView(StrEnum):
    HUMAN = "human"
    DIAGNOSTIC = "diagnostic"


class UserCommunicationMode(StrEnum):
    WRITE = "write"
    DICTATE = "dictate"
    CONVERSATION = "conversation"


class UserInteractionStatus(StrEnum):
    SUCCESS = "success"
    FAILED = "failed"


class _LocalResourceIntent(StrEnum):
    """The deliberately small, local-only resource intents understood by Core."""

    SEARCH = "search"
    REVEAL = "reveal"


class _DeveloperProjectIntent(StrEnum):
    """A narrow developer workflow intent, not a general application command."""

    OPEN_IN_VSCODE = "open_in_vscode"


@dataclass(frozen=True, slots=True)
class _TemporaryResourceReference:
    """A bounded, local-only reference to a user-named resource.

    This deliberately stores neither discovered paths nor an execution choice.
    A follow-up such as ``ezt nyisd meg VS Code-ban`` is resolved by searching
    the Platform again, so the Core never treats old UI output as authority.
    """

    source: str
    name_query: str


@dataclass(frozen=True, slots=True)
class UserInteractionRequest:
    """An explicit, one-turn user request independent of its display adapter."""

    kind: UserInteractionKind
    view: UserInteractionView = UserInteractionView.HUMAN
    skill_id: str | None = None
    skill_parameters: Mapping[str, str] = field(default_factory=dict)
    provider_id: str | None = None
    model: str | None = None
    user_text: str | None = None
    purpose: InteractionPurpose = InteractionPurpose.CHAT
    approve_remote_transmission: bool = False
    task_context_review_id: str | None = None
    source: str = "local_cli"
    conversation_id: str | None = None
    communication_mode: UserCommunicationMode = UserCommunicationMode.WRITE
    id: str = field(default_factory=lambda: str(uuid4()))
    requested_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.source.strip() or self.requested_at.tzinfo is None:
            raise ValueError("User interactions require a source and timezone-aware request time.")
        if not isinstance(self.communication_mode, UserCommunicationMode):
            raise ValueError("User interactions require a declared communication mode.")
        if self.conversation_id is not None and not re.fullmatch(r"[A-Za-z0-9_-]{8,80}", self.conversation_id):
            raise ValueError("conversation_id must be a local opaque identifier.")
        if self.task_context_review_id is not None and not re.fullmatch(r"[0-9a-f-]{36}", self.task_context_review_id):
            raise ValueError("task_context_review_id must be a local opaque review identifier.")
        if any(not key.strip() or not value.strip() for key, value in self.skill_parameters.items()):
            raise ValueError("Skill parameters require non-empty string keys and values.")
        object.__setattr__(self, "skill_parameters", MappingProxyType(dict(self.skill_parameters)))
        if self.kind is UserInteractionKind.STATUS:
            if any((self.skill_id, self.skill_parameters, self.provider_id, self.model, self.user_text, self.approve_remote_transmission, self.task_context_review_id)):
                raise ValueError("Status interactions cannot carry Skill or AI parameters.")
        elif self.kind is UserInteractionKind.SKILL:
            if not self.skill_id or not self.skill_id.strip() or any((self.provider_id, self.model, self.user_text, self.approve_remote_transmission, self.task_context_review_id)):
                raise ValueError("Skill interactions require an explicit Skill identifier and optional Skill parameters only.")
        elif self.kind is UserInteractionKind.MESSAGE:
            if self.skill_id or self.skill_parameters or not self.user_text or not self.user_text.strip():
                raise ValueError("Message interactions require user text and cannot carry Skill parameters.")
            if bool(self.provider_id) != bool(self.model):
                raise ValueError("Message interactions require both provider and model, or neither.")
            if self.approve_remote_transmission and not self.provider_id:
                raise ValueError("Remote transmission approval requires a selected provider and model.")
            if self.task_context_review_id is not None and not self.provider_id:
                raise ValueError("Task Context Review requires a selected provider and model.")
        elif self.skill_id or self.skill_parameters or not all((self.provider_id, self.model, self.user_text)):
            raise ValueError("AI interactions require provider, model and user text without a Skill identifier.")
        elif not all(value.strip() for value in (self.provider_id, self.model, self.user_text)):
            raise ValueError("AI interactions cannot contain blank provider, model or user text.")


@dataclass(frozen=True, slots=True)
class UserInteractionResponse:
    request_id: str
    kind: UserInteractionKind
    status: UserInteractionStatus
    completed_at: datetime
    human_message: str
    diagnostic: Mapping[str, object] = field(default_factory=dict)
    reason: str | None = None
    choices: tuple[Mapping[str, object], ...] = ()

    def __post_init__(self) -> None:
        if self.completed_at.tzinfo is None or not self.human_message.strip():
            raise ValueError("User interaction responses require a message and timezone-aware completion time.")
        object.__setattr__(self, "diagnostic", MappingProxyType(dict(self.diagnostic)))
        object.__setattr__(self, "choices", tuple(MappingProxyType(dict(choice)) for choice in self.choices))


class UserInteractionService:
    """Route only explicit requests through existing Core public boundaries."""

    _MAX_TEMPORARY_REFERENCES = 128
    _MAX_CONVERSATIONS = 128
    _MAX_CONTEXT_MESSAGES = 20
    _MAX_CONTEXT_MESSAGE_LENGTH = 4_000
    _MAX_CONTEXT_TOTAL_LENGTH = 24_000

    def __init__(self) -> None:
        self._temporary_references: dict[str, _TemporaryResourceReference] = {}
        self._temporary_conversations: dict[str, list[tuple[str, str]]] = {}
        self._reference_lock = RLock()

    def handle(self, core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        if request.kind is UserInteractionKind.STATUS:
            response = self._status(core, request)
        elif request.kind is UserInteractionKind.SKILL:
            response = self._skill(core, request)
        else:
            response = self._core_query(core, request)
            if response is None:
                response = self._ai_assisted_local_intent(core, request)
        if response is None and request.kind is UserInteractionKind.MESSAGE and not request.provider_id:
            response = UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.FAILED,
                datetime.now(timezone.utc),
                "Ehhez a kérdéshez nincs helyi, ellenőrzött út. Általános beszélgetéshez válassz nyelvi szolgáltatót és modellt.",
                {"route": "provider_selection_required"},
                "provider_and_model_required",
            )
        if response is None:
            response = self._ai(core, request)
        self._remember_conversation_turn(request, response)
        return response

    def _core_query(self, core: "Core", request: UserInteractionRequest) -> UserInteractionResponse | None:
        """Route a small, explicit set of system questions to verified Core sources.

        This first router is deliberately deterministic and narrow. Ambiguous
        language remains an explicit AI request rather than being guessed as a
        privileged system query.
        """
        text = (request.user_text or "").casefold()
        follow_up_intent = UserInteractionService._follow_up_resource_intent(request.user_text or "")
        if follow_up_intent is not None:
            resolved_query, reference = self._resolve_temporary_reference(request, "ezt")
            if reference is None or not reference.get("used", False):
                return self._unresolved_reference_response(
                    request, reference or {"used": False, "reason": "no_local_reference"}
                )
            response = UserInteractionService._local_resource_search(
                core,
                request,
                resolved_query,
                LocalResourceKind.DIRECTORY,
                follow_up_intent,
            )
            response = UserInteractionResponse(
                response.request_id,
                response.kind,
                response.status,
                response.completed_at,
                "Rendben, a korábbi helyi keresést Finder-jelöltekkel folytatom.\n\n"
                + response.human_message,
                response.diagnostic,
                response.reason,
                response.choices,
            )
            return self._with_reference_diagnostic(response, reference)
        developer_request = UserInteractionService._developer_project_request(request.user_text or "")
        if developer_request is not None:
            name_query, intent = developer_request
            resolved_query, reference = self._resolve_temporary_reference(request, name_query)
            if reference is not None and not reference.get("used", False):
                return self._unresolved_reference_response(request, reference)
            self._remember_temporary_reference(request, resolved_query)
            response = UserInteractionService._developer_project_workflow(
                core,
                request,
                resolved_query,
                intent,
            )
            return self._with_reference_diagnostic(response, reference)
        vocabulary_teach_request = UserInteractionService._vocabulary_teach_request(request.user_text or "")
        if vocabulary_teach_request is not None:
            return UserInteractionService._teach_application_alias(core, request, *vocabulary_teach_request)
        vocabulary_forget_request = UserInteractionService._vocabulary_forget_request(request.user_text or "")
        if vocabulary_forget_request is not None:
            return UserInteractionService._forget_application_alias(core, request, vocabulary_forget_request)
        if UserInteractionService._asks_user_vocabulary(request.user_text or ""):
            return UserInteractionService._describe_user_vocabulary(core, request)
        application_request = UserInteractionService._application_launch_request(request.user_text or "")
        if application_request is not None:
            alias = core.resolve_user_vocabulary_alias(application_request, VocabularyTargetKind.APPLICATION)
            lookup_name = alias.canonical_name if alias is not None else application_request
            local_response = UserInteractionService._application_launch_workflow(core, request, lookup_name)
            if alias is not None:
                local_response = UserInteractionResponse(
                    local_response.request_id, local_response.kind, local_response.status,
                    local_response.completed_at,
                    f"A helyi fogalomtár alapján „{alias.alias}” = „{alias.canonical_name}”.\n\n"
                    + local_response.human_message,
                    {**local_response.diagnostic, "user_vocabulary_alias": alias.alias,
                     "canonical_name": alias.canonical_name},
                    local_response.reason, local_response.choices,
                )
            if local_response.diagnostic.get("applications") or not request.provider_id or not request.model:
                return local_response
            translated = self._ai_assisted_local_intent(
                core, request, force_intent_translation=True
            )
            return translated or local_response
        resource_request = UserInteractionService._resource_request(request.user_text or "")
        if resource_request is not None:
            resource_query, resource_intent = resource_request
            resolved_query, reference = self._resolve_temporary_reference(request, resource_query)
            if reference is not None and not reference.get("used", False):
                return self._unresolved_reference_response(request, reference)
            self._remember_temporary_reference(request, resolved_query)
            response = UserInteractionService._local_resource_search(
                core,
                request,
                resolved_query,
                UserInteractionService._requested_resource_kind(request.user_text or ""),
                resource_intent,
            )
            return self._with_reference_diagnostic(response, reference)
        asks_integrations = any(phrase in text for phrase in ("integráció", "integraciok", "integrációk"))
        asks_shortcuts = any(phrase in text for phrase in ("shortcut", "shortcuts", "parancsikon")) and any(
            phrase in text for phrase in ("milyen", "list", "elérhető", "van")
        )
        asks_openable_applications = (
            any(phrase in text for phrase in ("milyen alkalmazás", "milyen program", "milyen app"))
            and any(phrase in text for phrase in ("megnyit", "nyithat", "elérhető", "tudsz"))
        )
        is_system_question = "all-is-one" in text or "rendszer" in text or asks_integrations or asks_shortcuts or asks_openable_applications
        if not is_system_question:
            return None
        asks_capabilities = any(phrase in text for phrase in ("képesség", "mit tud", "képes"))
        asks_status = any(phrase in text for phrase in ("státusz", "állapot", "status"))
        asks_providers = any(phrase in text for phrase in ("melyik ai", "elérhető modell", "modellek", "provider"))
        if asks_integrations:
            integrations = core.describe_integrations()
            lines = ["ALL-is-One által jelenleg deklarált technikai integrációk:"]
            for item in integrations:
                operations = ", ".join(str(value) for value in item["operation_ids"])
                lines.append(f"- {item['label']} ({item['platform']}): {operations}")
            lines.append("Ezek nem önálló jogosultságok: minden művelet továbbra is Core-javaslatot és jóváhagyást igényel.")
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.SUCCESS,
                datetime.now(timezone.utc),
                "\n".join(lines),
                {"route": "core_integration_catalog", "integrations": integrations},
            )
        if asks_shortcuts:
            try:
                shortcuts = core.describe_shortcuts()
            except (NotImplementedError, RuntimeError, ValueError) as error:
                return UserInteractionResponse(
                    request.id, request.kind, UserInteractionStatus.FAILED, datetime.now(timezone.utc),
                    "A macOS Shortcuts-katalógus jelenleg nem érhető el.",
                    {"route": "core_shortcuts_catalog"}, str(error),
                )
            message = (
                "A macOS Shortcuts jelenleg nem tartalmaz felismert Shortcutot."
                if not shortcuts else
                "A macOS Shortcuts által jelenleg felismert, csak olvasható katalogus:\n" + "\n".join(
                    f"- {name}" for name in shortcuts
                )
            )
            return UserInteractionResponse(
                request.id, request.kind, UserInteractionStatus.SUCCESS, datetime.now(timezone.utc), message,
                {"route": "core_shortcuts_catalog", "shortcuts": shortcuts,
                 "execution": "not_implemented"},
            )
        if asks_openable_applications:
            applications = core.describe_known_applications()
            if not applications:
                message = "A Platform Discovery jelenleg nem adott vissza megnyitható alkalmazást."
            else:
                names = ", ".join(item["name"] for item in applications)
                message = (
                    "A Platform Discovery által jelenleg felismert, láthatóan megnyitható alkalmazások: "
                    f"{names}.\n\nEgy alkalmazás megnyitásához külön, egyértelmű kérést adj, például: „Nyisd meg a Naptárat.”"
                )
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.SUCCESS,
                datetime.now(timezone.utc),
                message,
                {"route": "core_openable_application_list", "applications": applications},
            )
        if asks_capabilities:
            response = UserInteractionService._skill(
                core,
                UserInteractionRequest(
                    UserInteractionKind.SKILL,
                    request.view,
                    skill_id="system.orientation",
                    source=request.source,
                    id=request.id,
                    requested_at=request.requested_at,
                ),
            )
            return UserInteractionResponse(
                response.request_id, request.kind, response.status, response.completed_at,
                response.human_message,
                {**response.diagnostic, "route": "core_system_orientation"}, response.reason,
            )
        if asks_status:
            response = UserInteractionService._status(
                core,
                UserInteractionRequest(UserInteractionKind.STATUS, request.view, source=request.source, id=request.id, requested_at=request.requested_at),
            )
            return UserInteractionResponse(
                response.request_id, request.kind, response.status, response.completed_at,
                response.human_message,
                {**response.diagnostic, "route": "core_status"}, response.reason,
            )
        if asks_providers:
            options = core.describe_ai_options()
            lines = ["ALL-is-One által jelenleg felismert nyelvi szolgáltatók:"]
            for option in options:
                models = ", ".join(str(model) for model in option["models"]) or "nincs választható modell"
                lines.append(f"- {option['provider_id']}: {option['status']} ({option['data_route']}); modellek: {models}")
            return UserInteractionResponse(
                request.id, request.kind, UserInteractionStatus.SUCCESS, datetime.now(timezone.utc),
                "\n".join(lines), {"route": "core_provider_options", "providers": options},
            )
        return None

    def clear_temporary_references(self) -> None:
        """Forget all non-persistent interaction references owned by this Core service."""
        with self._reference_lock:
            self._temporary_references.clear()
            self._temporary_conversations.clear()

    def clear_conversation(self, conversation_id: str) -> None:
        """Forget only one closed conversation's transient history and references."""
        with self._reference_lock:
            self._temporary_references.pop(conversation_id, None)
            self._temporary_conversations.pop(conversation_id, None)

    def _conversation_history(self, request: UserInteractionRequest) -> tuple[tuple[str, str], ...]:
        if request.conversation_id is None:
            return ()
        with self._reference_lock:
            stored = tuple(self._temporary_conversations.get(request.conversation_id, ()))
        selected: list[tuple[str, str]] = []
        total = 0
        for role, content in reversed(stored):
            if selected and total + len(content) > self._MAX_CONTEXT_TOTAL_LENGTH:
                break
            selected.append((role, content[: self._MAX_CONTEXT_TOTAL_LENGTH]))
            total += len(selected[-1][1])
        return tuple(reversed(selected))

    def _remember_conversation_turn(
        self, request: UserInteractionRequest, response: UserInteractionResponse
    ) -> None:
        if request.conversation_id is None or request.kind not in {
            UserInteractionKind.MESSAGE,
            UserInteractionKind.AI,
        }:
            return
        user_text = (request.user_text or "").strip()[: self._MAX_CONTEXT_MESSAGE_LENGTH]
        assistant_text = response.human_message.strip()[: self._MAX_CONTEXT_MESSAGE_LENGTH]
        if not user_text or not assistant_text:
            return
        with self._reference_lock:
            if (
                request.conversation_id not in self._temporary_conversations
                and len(self._temporary_conversations) >= self._MAX_CONVERSATIONS
            ):
                self._temporary_conversations.pop(next(iter(self._temporary_conversations)))
            messages = self._temporary_conversations.setdefault(request.conversation_id, [])
            messages.extend((("user", user_text), ("assistant", assistant_text)))
            del messages[:-self._MAX_CONTEXT_MESSAGES]

    def _resolve_temporary_reference(
        self, request: UserInteractionRequest, name_query: str
    ) -> tuple[str, Mapping[str, object] | None]:
        if not self._is_reference_word(name_query) or request.conversation_id is None:
            return name_query, None
        with self._reference_lock:
            reference = self._temporary_references.get(request.conversation_id)
        if reference is None or reference.source != request.source:
            return name_query, {"used": False, "reason": "no_local_reference"}
        return reference.name_query, {"used": True, "source": "temporary_local_reference"}

    def _remember_temporary_reference(self, request: UserInteractionRequest, name_query: str) -> None:
        if request.conversation_id is None or self._is_reference_word(name_query):
            return
        with self._reference_lock:
            if len(self._temporary_references) >= self._MAX_TEMPORARY_REFERENCES:
                self._temporary_references.pop(next(iter(self._temporary_references)))
            self._temporary_references[request.conversation_id] = _TemporaryResourceReference(
                request.source, name_query
            )

    @staticmethod
    def _is_reference_word(value: str) -> bool:
        return value.casefold().strip() in {"ezt", "azt", "erre", "arra"}

    @staticmethod
    def _follow_up_resource_intent(text: str) -> _LocalResourceIntent | None:
        """Recognise a deliberately small, local follow-up without using an AI.

        The phrase has no target by itself.  It therefore succeeds only when
        the same local interaction has an earlier user-named reference.
        """
        value = " ".join(text.casefold().strip().strip("‘’'\"“”?!.").split())
        value = re.sub(r"[-‐‑–—]", " ", value)
        value = re.sub(r"^(?:rendben[,.]?\s+)?(?:akkor\s+)?", "", value)
        has_explicit_target = any(term in value for term in ("mappa", "könyvtár", "projekt", "fájl"))
        requests_finder = "finder" in value and any(
            phrase in value for phrase in ("inkább", "nyisd meg", "nyisd ki", "mutasd meg")
        )
        if not has_explicit_target and requests_finder:
            return _LocalResourceIntent.REVEAL
        return None

    @staticmethod
    def _with_reference_diagnostic(
        response: UserInteractionResponse, reference: Mapping[str, object] | None
    ) -> UserInteractionResponse:
        if reference is None:
            return response
        return UserInteractionResponse(
            response.request_id, response.kind, response.status, response.completed_at,
            response.human_message, {**response.diagnostic, "conversation_reference": dict(reference)},
            response.reason, response.choices,
        )

    @staticmethod
    def _unresolved_reference_response(
        request: UserInteractionRequest, reference: Mapping[str, object]
    ) -> UserInteractionResponse:
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.FAILED,
            datetime.now(timezone.utc),
            "Nem tudom, mire utal az „ezt” vagy „azt”. Nevezd meg újra a mappát vagy projektet; "
            "nem használtam fel más felület korábbi üzenetét.",
            {"route": "core_temporary_reference", "conversation_reference": dict(reference)},
            "temporary_reference_not_available",
        )

    def _ai_assisted_local_intent(
        self, core: "Core", request: UserInteractionRequest, *, force_intent_translation: bool = False
    ) -> UserInteractionResponse | None:
        """Ask an explicitly selected provider for one narrow, non-authoritative intent.

        The provider never receives local resource candidates, an application
        catalogue, a path, an authorisation or an execution result.  Its JSON
        claim is converted back into the same local Core workflow used by the
        deterministic wording, and is independently checked there.
        """
        if (
            request.kind is not UserInteractionKind.MESSAGE
            or not request.provider_id
            or not request.model
            or (
                not force_intent_translation
                and not UserInteractionService._may_describe_local_project_action(request.user_text or "")
                and not self._is_contextual_action_followup(request)
            )
        ):
            return None
        try:
            applications = core.describe_known_applications()
        except (NotImplementedError, RuntimeError, ValueError):
            applications = ()
        application_names = tuple(
            item["name"] for item in applications if isinstance(item.get("name"), str)
        )
        history = self._conversation_history(request)
        prompt = AIIntentTranslator.prompt(
            request.user_text or "",
            known_application_names=application_names,
            conversation_history=history,
        )
        context = replace(
            core.build_verified_core_context(request.provider_id, request.model),
            conversation_mode=ProviderConversationMode.INTENT_TRANSLATION,
        )
        interaction = AIInteractionRequest(
            request.provider_id,
            request.model,
            context.provider_text(prompt),
            InteractionPurpose.ANALYZE,
            id=request.id,
        )
        is_remote = core.is_remote_provider(interaction.provider_id)
        if is_remote:
            summary = RemoteRequestSummary(
                interaction.provider_id,
                interaction.model,
                interaction.id,
                frozenset(
                    {
                        RemoteDataClass.USER_MESSAGE,
                        RemoteDataClass.VERIFIED_SESSION_CONTEXT,
                        RemoteDataClass.VERIFIED_PLATFORM_CONTEXT,
                        *((RemoteDataClass.CONVERSATION_HISTORY,) if history else ()),
                    }
                ),
            )
            approval = (
                RemoteTransmissionApproval(interaction.provider_id, interaction.id, summary.data_classes)
                if request.approve_remote_transmission
                else None
            )
            result = core.interact_ai(interaction, remote_summary=summary, remote_approval=approval)
        else:
            result = core.interact_ai(interaction)
        if result.status is not InteractionStatus.SUCCESS or result.content is None:
            return None
        translated = AIIntentTranslator.parse(result.content)
        if translated is None or translated.kind is LocalIntentKind.UNKNOWN:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.FAILED,
                datetime.now(timezone.utc),
                "Nem tudtam a kérést biztonságos, helyi műveleti szándékként értelmezni. "
                "Fogalmazd meg, melyik projektet vagy mappát nyissam meg VS Code-ban.",
                {
                    "route": "core_ai_assisted_local_intent",
                    "intent_translation": {
                        "intent": "unknown",
                        "provider_id": result.provider_id,
                        "model": result.model,
                        "content_origin": result.content_origin.value if result.content_origin is not None else None,
                        "data_route": "remote" if is_remote else "local",
                    },
                },
                "intent_translation_unknown",
            )
        if translated.kind is LocalIntentKind.OPEN_IN_VSCODE:
            response = UserInteractionService._developer_project_workflow(
                core,
                request,
                translated.target_name or "",
                _DeveloperProjectIntent.OPEN_IN_VSCODE,
            )
            return UserInteractionResponse(
                response.request_id,
                response.kind,
                response.status,
                response.completed_at,
                response.human_message,
                {
                    **response.diagnostic,
                    "route": "core_ai_assisted_local_intent",
                    "intent_translation": {
                        "intent": translated.kind.value,
                        "target_name": translated.target_name,
                        "provider_id": result.provider_id,
                        "model": result.model,
                        "content_origin": result.content_origin.value if result.content_origin is not None else None,
                        "data_route": "remote" if is_remote else "local",
                    },
                },
                response.reason,
                response.choices,
            )
        if translated.kind is LocalIntentKind.REVEAL_IN_FINDER:
            self._remember_temporary_reference(request, translated.target_name or "")
            response = UserInteractionService._local_resource_search(
                core,
                request,
                translated.target_name or "",
                LocalResourceKind.DIRECTORY,
                _LocalResourceIntent.REVEAL,
            )
            return UserInteractionResponse(
                response.request_id,
                response.kind,
                response.status,
                response.completed_at,
                response.human_message,
                {
                    **response.diagnostic,
                    "route": "core_ai_assisted_local_intent",
                    "intent_translation": {
                        "intent": translated.kind.value,
                        "target_name": translated.target_name,
                        "provider_id": result.provider_id,
                        "model": result.model,
                        "content_origin": result.content_origin.value if result.content_origin is not None else None,
                        "data_route": "remote" if is_remote else "local",
                    },
                },
                response.reason,
                response.choices,
            )
        if translated.kind is LocalIntentKind.OPEN_APPLICATION:
            response = UserInteractionService._application_launch_workflow(
                core, request, translated.target_name or ""
            )
            return UserInteractionResponse(
                response.request_id,
                response.kind,
                response.status,
                response.completed_at,
                response.human_message,
                {
                    **response.diagnostic,
                    "route": "core_ai_assisted_local_intent",
                    "intent_translation": {
                        "intent": translated.kind.value,
                        "target_name": translated.target_name,
                        "provider_id": result.provider_id,
                        "model": result.model,
                        "content_origin": result.content_origin.value if result.content_origin is not None else None,
                        "data_route": "remote" if is_remote else "local",
                        "known_application_count": len(application_names),
                    },
                },
                response.reason,
                response.choices,
            )
        return None

    def _is_contextual_action_followup(self, request: UserInteractionRequest) -> bool:
        if not self._conversation_history(request):
            return False
        normalized = " ".join((request.user_text or "").casefold().split())
        return normalized.strip(" .!?") in {
            "nyisd meg",
            "nyisd ki",
            "indítsd el",
            "akkor nyisd meg",
            "akkor nyisd ki",
            "akkor indítsd el",
        }

    @staticmethod
    def _may_describe_local_project_action(text: str) -> bool:
        """Use the remote translator only for likely local project requests.

        This small local routing guard avoids sending ordinary conversation to
        the translator and is not an action recogniser: the provider still
        chooses only from the declared JSON vocabulary.
        """
        normalized = text.casefold()
        mentions_target = any(term in normalized for term in ("projekt", "mapp", "könyvtár", "fájl"))
        mentions_application = any(term in normalized for term in ("alkalmaz", "program", " app"))
        mentions_action = any(
            term in normalized for term in ("nyisd", "nyit", "indít", "mutasd", "keresd", "találd", "hol van")
        )
        return (mentions_target or mentions_application) and mentions_action

    @staticmethod
    def _developer_project_request(text: str) -> tuple[str, _DeveloperProjectIntent] | None:
        """Recognise an intentionally narrow, local VS Code project request.

        The result is still only a candidate list.  It never invokes VS Code
        or reads the workspace until the user explicitly chooses an exact
        visible candidate in the Interaction surface.
        """
        value = text.strip().strip("‘’'\"“”?!.")
        # Hungarian follow-ups naturally put the demonstrative first:
        # "És ezt nyisd meg VS Code-ban."  Canonicalise only that transparent
        # grammatical form before applying the same narrow parser below.
        value = re.sub(
            r"^(?:és\s+)?(ezt|azt)\s+(nyisd\s+(?:meg|ki))\s+",
            r"\2 \1 ",
            value,
            flags=re.IGNORECASE,
        )
        application_first = re.fullmatch(
            r"(?:és\s+)?(?:nyisd\s+meg|nyisd\s+ki)\s+(?:vs\s*code|visual\s+studio\s+code)"
            r"(?:-?(?:ban|ben))?\s+(?:(?:az|a)\s+)?(?P<name>.+?)"
            r"(?:\s+(?:projektet|projekt|mappát|mappa))?",
            value,
            flags=re.IGNORECASE,
        )
        if application_first is not None:
            name = UserInteractionService._normalise_resource_query(application_first.group("name"))
            return (name, _DeveloperProjectIntent.OPEN_IN_VSCODE) if len(name) >= 2 else None
        match = re.fullmatch(
            r"(?:és\s+)?(?:nyisd\s+meg|nyisd\s+ki)\s+(?:(?:az|a)\s+)?(?P<name>.+?)"
            r"(?:\s+(?:projektet|projekt|mappát|mappa))?\s+"
            r"(?:vs\s*code|visual\s+studio\s+code)(?:-?(?:ban|ben))?",
            value,
            flags=re.IGNORECASE,
        )
        if match is None:
            return None
        name = UserInteractionService._normalise_resource_query(match.group("name"))
        return (name, _DeveloperProjectIntent.OPEN_IN_VSCODE) if len(name) >= 2 else None

    @staticmethod
    def _developer_project_workflow(
        core: "Core",
        request: UserInteractionRequest,
        name_query: str,
        intent: _DeveloperProjectIntent,
    ) -> UserInteractionResponse:
        lookup_query = UserInteractionService._normalise_resource_query(name_query)
        try:
            candidates = core.search_local_resources(
                lookup_query, maximum_results=10, kind=LocalResourceKind.DIRECTORY
            )
            applications = core.find_known_applications("Visual Studio Code")
        except (NotImplementedError, RuntimeError, ValueError) as error:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.FAILED,
                datetime.now(timezone.utc),
                "A helyi fejlesztői projekt-előkészítés ezen a rendszeren most nem érhető el.",
                {
                    "route": "core_developer_project_workflow",
                    "name_query": name_query,
                    "lookup_query": lookup_query,
                },
                str(error),
            )

        candidate_match = "exact"
        if not candidates:
            candidates = UserInteractionService._similar_local_resource_candidates(
                core, lookup_query, LocalResourceKind.DIRECTORY
            )
            candidate_match = "similar" if candidates else "none"

        if not candidates:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.SUCCESS,
                datetime.now(timezone.utc),
                f"Nem találtam helyi projektjelöltet erre: „{name_query}”. Nem nyitottam meg semmit.",
                {
                    "route": "core_developer_project_workflow",
                    "name_query": name_query,
                    "lookup_query": lookup_query,
                    "intent": intent.value,
                },
            )
        if len(applications) != 1:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.SUCCESS,
                datetime.now(timezone.utc),
                "Találtam helyi projektjelöltet, de a Platform Discovery nem azonosított egyetlen, "
                "egyértelmű Visual Studio Code alkalmazást. Nem nyitottam meg semmit.",
                {
                    "route": "core_developer_project_workflow",
                    "name_query": name_query,
                    "lookup_query": lookup_query,
                    "intent": intent.value,
                    "candidates": tuple(UserInteractionService._candidate_diagnostic(item) for item in candidates),
                    "applications": applications,
                },
            )

        application = applications[0]
        choices: list[dict[str, str]] = []
        singular = len(candidates) == 1
        for candidate in candidates:
            choices.append({
                "kind": "macos.application.open_document",
                "label": f"Projekt megnyitása VS Code-ban — {candidate.relative_path}",
                "target_path": candidate.absolute_path,
                "application_path": application["path"],
                "relative_path": candidate.relative_path,
                "resource_kind": candidate.kind.value,
                "auto_execute": "true" if singular and candidate_match == "exact" else "false",
            })
            choices.append({
                "kind": "workspace.project.orientation",
                "label": f"Javaslat: projekt- és Git-áttekintés — {candidate.relative_path}",
                "target_path": candidate.absolute_path,
                "relative_path": candidate.relative_path,
                "resource_kind": candidate.kind.value,
                "suggestion": "true",
            })
        message = (
            f"Megtaláltam ezt a helyi projektet: „{candidates[0].relative_path}”. "
            "A kérésed alapján megnyitom VS Code-ban. A kapcsolódó, csak olvasó javaslatot külön megjelenítem."
            if singular and candidate_match == "exact"
            else (
                f"Nem találtam pontos projektnevet erre: „{name_query}”. "
                "Ezek a helyi jelöltek hasonlítanak rá; válaszd ki, ha erre gondoltál."
                if candidate_match == "similar"
                else (
                    f"Több helyi projektjelöltet találtam erre: „{name_query}”. "
                    "Válaszd ki a projektet és a kívánt, látható műveletet."
                )
            )
        )
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            message,
            {
                "route": "core_developer_project_workflow",
                "name_query": name_query,
                "lookup_query": lookup_query,
                "intent": intent.value,
                "candidate_match": candidate_match,
                "application": application,
                "candidates": tuple(UserInteractionService._candidate_diagnostic(item) for item in candidates),
            },
            choices=tuple(choices),
        )

    @staticmethod
    def _application_launch_request(text: str) -> str | None:
        """Recognise one narrow Hungarian request to visibly open an application.

        This is deliberately separate from document and folder handling.  It
        accepts only an explicit open/start verb and returns a *name query*,
        never a path or a command.
        """
        value = text.strip().strip("‘’'\"“”?!.")
        # A greeting does not change the local intent.  Keep this deliberately
        # narrow: it accepts only a leading Hungarian greeting before the same
        # explicit open/start request, not arbitrary conversational prose.
        value = re.sub(
            r"^(?:szia|helló|hello)(?:\s*,?\s*[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű-]+)?[!,.]*\s+",
            "",
            value,
            flags=re.IGNORECASE,
        )
        match = re.fullmatch(
            r"(?:és\s+)?(?:kérlek\s+)?(?:nyisd\s+(?:meg|ki)|indítsd\s+el|"
            r"meg\s+tudod\s+nyitni|tudod\s+megnyitni|megnyitnád)\s+"
            r"(?:(?:az|a)\s+)?(?P<name>.+?)"
            r"(?:\s+(?:alkalmazást|alkalmazás|appot|app|programot|program))?",
            value,
            flags=re.IGNORECASE,
        )
        if match is None:
            return None
        name = match.group("name").strip()
        lowered = name.casefold()
        if any(term in lowered for term in ("mapp", "könyvt", "projek", "fájl", "vs code", "visual studio code")):
            return None
        # Minimal Hungarian accusative normalisation.  It is only a search
        # hint; the Core still accepts solely a Platform-discovered app.
        name = re.sub(r"(?:at|et|ot|öt|át|ét)$", "", name, flags=re.IGNORECASE)
        name = re.sub(r"^finder(?:t)?$", "Finder", name, flags=re.IGNORECASE)
        name = re.sub(r"[-\s]+$", "", name)
        query = UserInteractionService._normalise_application_query(name)
        return query if len(query) >= 2 else None

    @staticmethod
    def _vocabulary_teach_request(text: str) -> tuple[str, str] | None:
        """Recognise one explicit, language-independent alias teaching sentence."""
        value = text.strip().strip("‘’'\"“”?!. ")
        match = re.fullmatch(
            r"(?:tanuld\s+meg|jegyezd\s+meg)\s*,?\s*hogy\s+(?P<alias>.+?)\s*=\s*(?P<canonical>.+?)",
            value,
            flags=re.IGNORECASE,
        )
        if match is None:
            return None
        alias, canonical = match.group("alias").strip(), match.group("canonical").strip()
        return (alias, canonical) if alias and canonical else None

    @staticmethod
    def _asks_user_vocabulary(text: str) -> bool:
        value = text.casefold()
        return any(phrase in value for phrase in (
            "milyen elnevezéseket tanultál", "milyen szavakat tanultál", "fogalomtár", "szótárad"))

    @staticmethod
    def _vocabulary_forget_request(text: str) -> str | None:
        value = text.strip().strip("‘’'\"“”?!. ")
        match = re.fullmatch(r"felejtsd\s+el\s*,?\s*hogy\s+(?P<alias>.+?)", value, flags=re.IGNORECASE)
        return match.group("alias").strip() if match is not None and match.group("alias").strip() else None

    @staticmethod
    def _teach_application_alias(
        core: "Core", request: UserInteractionRequest, alias: str, canonical: str
    ) -> UserInteractionResponse:
        try:
            entry = core.teach_user_vocabulary_alias(alias, canonical, VocabularyTargetKind.APPLICATION)
        except (RuntimeError, ValueError) as error:
            return UserInteractionResponse(
                request.id, request.kind, UserInteractionStatus.FAILED, datetime.now(timezone.utc),
                f"Nem tanultam meg ezt az elnevezést: „{alias}” → „{canonical}”. A cél csak pontosan Platform által felismert alkalmazás lehet.",
                {"route": "core_user_vocabulary_teach", "alias": alias, "canonical_name": canonical}, str(error),
            )
        return UserInteractionResponse(
            request.id, request.kind, UserInteractionStatus.SUCCESS, datetime.now(timezone.utc),
            f"Helyben, titkosított tárolóban megtanultam: „{entry.alias}” = „{entry.canonical_name}”. Újraindítás után is megmarad, amíg kifejezetten el nem felejted.",
            {"route": "core_user_vocabulary_teach", "alias": entry.alias,
             "canonical_name": entry.canonical_name, "target_kind": entry.target_kind.value,
             "retention": "until_deleted"},
        )

    @staticmethod
    def _forget_application_alias(core: "Core", request: UserInteractionRequest, alias: str) -> UserInteractionResponse:
        try:
            forgotten = core.forget_user_vocabulary_alias(alias, VocabularyTargetKind.APPLICATION)
        except (RuntimeError, ValueError) as error:
            return UserInteractionResponse(
                request.id, request.kind, UserInteractionStatus.FAILED, datetime.now(timezone.utc),
                "A helyi fogalomtár módosítása most nem érhető el.",
                {"route": "core_user_vocabulary_forget", "alias": alias}, str(error),
            )
        return UserInteractionResponse(
            request.id, request.kind, UserInteractionStatus.SUCCESS, datetime.now(timezone.utc),
            (f"Elfelejtettem a helyi elnevezést: „{alias}”." if forgotten
             else f"Nem volt ilyen helyi alkalmazás-elnevezés: „{alias}”."),
            {"route": "core_user_vocabulary_forget", "alias": alias, "forgotten": forgotten},
        )

    @staticmethod
    def _describe_user_vocabulary(core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        entries = core.describe_user_vocabulary(VocabularyTargetKind.APPLICATION)
        if not entries:
            message = "Ebben a munkamenetben még nincs megtanított helyi alkalmazás-elnevezés. Példa: „Tanuld meg, hogy naptár = Calendar”."
        else:
            message = "Ebben a munkamenetben megtanított alkalmazás-elnevezések:\n" + "\n".join(
                f"- „{entry.alias}” = „{entry.canonical_name}”" for entry in entries
            )
        return UserInteractionResponse(
            request.id, request.kind, UserInteractionStatus.SUCCESS, datetime.now(timezone.utc), message,
            {"route": "core_user_vocabulary_list", "entries": tuple(
                {"alias": entry.alias, "canonical_name": entry.canonical_name, "target_kind": entry.target_kind.value}
                for entry in entries)},
        )

    @staticmethod
    def _application_launch_workflow(
        core: "Core", request: UserInteractionRequest, name_query: str
    ) -> UserInteractionResponse:
        """Offer only Platform-discovered applications for visible opening."""
        try:
            applications = core.find_known_applications(name_query)
        except (NotImplementedError, RuntimeError, ValueError) as error:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.FAILED,
                datetime.now(timezone.utc),
                "A helyi alkalmazáskeresés ezen a rendszeren most nem érhető el.",
                {"route": "core_application_launch", "name_query": name_query},
                str(error),
            )
        if not applications:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.SUCCESS,
                datetime.now(timezone.utc),
                f"Nem találtam Platform által felismert alkalmazást erre: „{name_query}”. Nem indítottam el semmit.",
                {"route": "core_application_launch", "name_query": name_query, "applications": ()},
            )
        singular = len(applications) == 1
        choices = tuple(
            {
                "kind": "macos.application.open",
                "label": f"Alkalmazás megnyitása — {application['name']}",
                "application_path": application["path"],
                "application_name": application["name"],
                "auto_execute": "true" if singular else "false",
            }
            for application in applications
        )
        message = (
            f"Megtaláltam a Platform által felismert alkalmazást: „{applications[0]['name']}”. A kérésed alapján megnyitom."
            if singular
            else f"Több Platform által felismert alkalmazást találtam erre: „{name_query}”. Válaszd ki, melyiket nyissam meg."
        )
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            message,
            {"route": "core_application_launch", "name_query": name_query, "applications": applications},
            choices=choices,
        )

    @staticmethod
    def _normalise_application_query(value: str) -> str:
        return " ".join("".join(character if character.isalnum() else " " for character in value.casefold()).split())

    @staticmethod
    def _resource_request(text: str) -> tuple[str, _LocalResourceIntent] | None:
        """Recognise only small, deterministic Hungarian local resource intents.

        The parser extracts a name, never a path.  ``REVEAL`` does not execute
        anything: it only makes the existing, exact-candidate Core approval
        path available in the Human View.
        """
        value = text.strip().strip("‘’'\"“”?!.")
        value = re.sub(r"^és\s+", "", value, flags=re.IGNORECASE)
        # Hungarian speakers commonly put the destination first: "A Finder
        # nyisd meg..." or "Finderben keresd meg...". Finder is a bounded
        # destination here, never part of the resource name.
        value = re.sub(
            r"^(?:a\s+)?finder(?:ben|ban)?\s+", "", value, flags=re.IGNORECASE
        )
        lowered = value.casefold()
        named_folder = re.fullmatch(
            r"(?P<name>.+?)\s+nevű\s+(?:mappát|mappa|könyvtárat|könyvtár)\s+"
            r"(?P<verb>találsz|keresd\s+meg|kered\s+meg|nyisd\s+meg|nyisd\s+ki|mutasd\s+meg)",
            value,
            flags=re.IGNORECASE,
        )
        if named_folder is not None:
            name = UserInteractionService._normalise_resource_query(named_folder.group("name"))
            intent = UserInteractionService._intent_for_verb(named_folder.group("verb"))
            return (name, intent) if len(name) >= 2 else None
        prefixes = (
            ("nyisd meg ", _LocalResourceIntent.REVEAL),
            ("nyisd ki ", _LocalResourceIntent.REVEAL),
            ("mutasd meg ", _LocalResourceIntent.REVEAL),
            ("keresd meg ", _LocalResourceIntent.SEARCH),
            ("kered meg ", _LocalResourceIntent.SEARCH),
            ("keress rá ", _LocalResourceIntent.SEARCH),
            ("találd meg ", _LocalResourceIntent.SEARCH),
            ("hol van ", _LocalResourceIntent.SEARCH),
        )
        selected = next(((prefix, intent) for prefix, intent in prefixes if lowered.startswith(prefix)), None)
        if selected is None:
            return None
        prefix, intent = selected
        name = value[len(prefix):].strip()
        name = re.sub(r"^(?:a|az)\s+", "", name, flags=re.IGNORECASE)
        # "nyisd meg az X mappát Finderben" is a resource request whose
        # destination application is explicit, not part of the resource name.
        name = re.sub(r"\s+(?:a\s+)?finder-?(?:ben|ban)$", "", name, flags=re.IGNORECASE)
        name = re.sub(r"\s+(?:mappát|mappa|könyvtárat|könyvtár|fájlt|fájl)$", "", name, flags=re.IGNORECASE)
        name = re.sub(r"\s+nevű$", "", name, flags=re.IGNORECASE)
        name = UserInteractionService._normalise_resource_query(name)
        return (name, intent) if len(name) >= 2 else None

    @staticmethod
    def _normalise_resource_query(value: str) -> str:
        """Apply only transparent user-language aliases before local lookup.

        This is not fuzzy matching and never changes a returned filename.  It
        merely maps the common Hungarian natural-language spelling ``projekt``
        to the English ``project`` token used by many local development
        folders, including forms separated with spaces, hyphens or underscores.
        """
        text = value.strip()
        return re.sub(r"(^|[_\-\s])projekt(?=$|[_\-\s])", r"\1project", text, flags=re.IGNORECASE)

    @staticmethod
    def _similar_local_resource_candidates(
        core: "Core",
        name_query: str,
        kind: LocalResourceKind | None,
    ) -> tuple[LocalResourceCandidate, ...]:
        """Return bounded, Core-ranked suggestions after an exact lookup failed.

        The Platform still returns only discovered local facts.  The Core
        performs the interpretation: it asks for a few meaningful name tokens,
        ranks the returned candidates locally and never turns a suggestion into
        an automatic action.
        """
        tokens = sorted(
            {token for token in re.split(r"[^0-9A-Za-zÀ-ÖØ-öø-ÿ]+", name_query.casefold()) if len(token) >= 3},
            key=lambda token: (-len(token), token),
        )[:3]
        if not tokens:
            return ()
        found: dict[str, LocalResourceCandidate] = {}
        for token in tokens:
            for candidate in core.search_local_resources(token, maximum_results=20, kind=kind):
                found.setdefault(candidate.absolute_path, candidate)

        target = UserInteractionService._comparison_name(name_query)
        ranked = sorted(
            (
                (UserInteractionService._name_similarity(target, UserInteractionService._comparison_name(candidate.display_name)), candidate)
                for candidate in found.values()
            ),
            key=lambda item: (-item[0], item[1].relative_path.casefold()),
        )
        return tuple(candidate for score, candidate in ranked if score >= 0.64)[:3]

    @staticmethod
    def _comparison_name(value: str) -> str:
        return "".join(character for character in value.casefold() if character.isalnum())

    @staticmethod
    def _name_similarity(left: str, right: str) -> float:
        if not left or not right:
            return 0.0
        return SequenceMatcher(a=left, b=right, autojunk=False).ratio()

    @staticmethod
    def _intent_for_verb(verb: str) -> _LocalResourceIntent:
        return (
            _LocalResourceIntent.REVEAL
            if verb.casefold() in {"nyisd meg", "nyisd ki", "mutasd meg"}
            else _LocalResourceIntent.SEARCH
        )

    @staticmethod
    def _local_resource_search(
        core: "Core",
        request: UserInteractionRequest,
        name_query: str,
        kind: LocalResourceKind | None,
        intent: _LocalResourceIntent,
    ) -> UserInteractionResponse:
        try:
            lookup_query = UserInteractionService._normalise_resource_query(name_query)
            candidates = core.search_local_resources(
                lookup_query, maximum_results=10, kind=kind
            )
        except (NotImplementedError, RuntimeError, ValueError) as error:
            return UserInteractionResponse(
                request.id,
                request.kind,
                UserInteractionStatus.FAILED,
                datetime.now(timezone.utc),
                "A helyi erőforrás-keresés ezen a rendszeren most nem érhető el.",
                {
                    "route": f"core_local_resource_{intent.value}",
                    "name_query": name_query,
                    "lookup_query": UserInteractionService._normalise_resource_query(name_query),
                },
                str(error),
            )

        candidate_match = "exact"
        if not candidates:
            candidates = UserInteractionService._similar_local_resource_candidates(core, lookup_query, kind)
            candidate_match = "similar" if candidates else "none"

        choice_items = tuple(
            UserInteractionService._candidate_choice(
                item,
                auto_execute=(
                    intent is _LocalResourceIntent.REVEAL
                    and len(candidates) == 1
                    and candidate_match == "exact"
                ),
            )
            for item in candidates
        )
        diagnostic = {
            "route": f"core_local_resource_{intent.value}",
            "name_query": name_query,
            "lookup_query": lookup_query,
            "intent": intent.value,
            "candidate_match": candidate_match,
            "candidates": tuple(UserInteractionService._candidate_diagnostic(item) for item in candidates),
        }
        if not candidates:
            message = f"Nem találtam helyi jelöltet erre: „{name_query}”. Nem nyitottam meg semmit."
        elif candidate_match == "similar":
            lines = [
                f"Nem találtam pontos helyi nevet erre: „{name_query}”. "
                "Ezek a helyi jelöltek hasonlítanak rá; válaszd ki, ha erre gondoltál."
            ]
            lines.extend(
                f"- {UserInteractionService._kind_human(item).capitalize()}: {item.relative_path}"
                for item in candidates
            )
            lines.append("Nem nyitottam meg semmit; a választás külön, látható művelet marad.")
            message = "\n".join(lines)
        elif len(candidates) == 1:
            item = candidates[0]
            if intent is _LocalResourceIntent.REVEAL:
                message = (
                    f"Megtaláltam ezt a helyi {UserInteractionService._kind_human(item)}: „{item.relative_path}”. "
                    "A kérésed alapján megmutatom a Finderben."
                )
            else:
                message = (
                    f"Egy helyi {UserInteractionService._kind_human(item)} találtam: „{item.relative_path}”. "
                    "Még nem nyitottam meg és nem módosítottam semmit."
                )
        else:
            lines = [
                (
                    f"Több helyi jelöltet találtam erre: „{name_query}”. Válaszd ki, "
                    "melyiket mutathatom meg a Finderben."
                    if intent is _LocalResourceIntent.REVEAL
                    else f"Több helyi jelöltet találtam erre: „{name_query}”. Melyikre gondoltál?"
                )
            ]
            lines.extend(
                f"- {UserInteractionService._kind_human(item).capitalize()}: {item.relative_path}"
                for item in candidates
            )
            lines.append("Egyiket sem nyitottam meg; a gomb csak a kiválasztott találatra vonatkozik.")
            message = "\n".join(lines)
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            message,
            diagnostic,
            choices=choice_items,
        )

    @staticmethod
    def _candidate_diagnostic(candidate: LocalResourceCandidate) -> dict[str, str]:
        return {
            "display_name": candidate.display_name,
            "absolute_path": candidate.absolute_path,
            "relative_path": candidate.relative_path,
            "kind": candidate.kind.value,
        }

    @staticmethod
    def _requested_resource_kind(text: str) -> LocalResourceKind | None:
        normalized = text.casefold()
        if re.search(r"\b(?:mappát|mappa|könyvtárat|könyvtár)\b", normalized):
            return LocalResourceKind.DIRECTORY
        if re.search(r"\b(?:fájlt|fájl)\b", normalized):
            return LocalResourceKind.FILE
        return None

    @staticmethod
    def _candidate_choice(
        candidate: LocalResourceCandidate, *, auto_execute: bool = False
    ) -> dict[str, str]:
        """A visible, exact target the user may explicitly choose to reveal."""
        return {
            "kind": "macos.finder.reveal",
            "label": f"Megmutatás a Finderben — {candidate.relative_path}",
            "target_path": candidate.absolute_path,
            "relative_path": candidate.relative_path,
            "resource_kind": candidate.kind.value,
            "auto_execute": "true" if auto_execute else "false",
        }

    @staticmethod
    def _kind_human(candidate: LocalResourceCandidate) -> str:
        return "mappát" if candidate.kind.value == "directory" else "fájlt"

    @staticmethod
    def _status(core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        snapshot = core.inspect_self()
        integrity = snapshot.integrity.details
        runtime_state = snapshot.runtime_state.details
        technical_status = str(integrity.get("technical_status", "unknown"))
        trust_status = str(integrity.get("trust_status", "unknown"))
        session_safety = runtime_state.get("session_safety", {"state": "unknown"})
        local_authentication = runtime_state.get(
            "local_platform_authentication", {"status": "not_implemented", "assurance": "none"}
        )
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS,
            datetime.now(timezone.utc),
            f"ALL-is-One is {runtime_state['core_state']}. Integrity: {technical_status} ({trust_status}). Local session: {session_safety['state']}. Owner context: {local_authentication['status']} ({local_authentication['assurance']}).",
            {
                "core_state": runtime_state["core_state"],
                "integrity": integrity,
                "skill_ids": runtime_state["skill_ids"],
                "self_model_created_at": snapshot.created_at.isoformat(),
                "session_safety": session_safety,
                "local_platform_authentication": local_authentication,
            },
        )

    @staticmethod
    def _skill(core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        result = core.run_skill(
            SkillRequest(request.skill_id or "", source=request.source, parameters=request.skill_parameters)
        )
        successful = result.status is SkillStatus.SUCCESS
        summary = result.payload.get("human_summary") if successful else None
        if successful and result.skill_id == "workspace.project_orientation":
            summary = UserInteractionService._workspace_orientation_summary(result.payload)
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS if successful else UserInteractionStatus.FAILED,
            datetime.now(timezone.utc),
            summary if isinstance(summary, str) else (
                f"Skill '{result.skill_id}' completed."
                if successful
                else f"Skill '{result.skill_id}' is unavailable: {result.status.value}."
            ),
            {
                "skill_id": result.skill_id,
                "skill_status": result.status.value,
                "payload": result.payload,
                "reason": result.reason,
            },
            None if successful else result.reason or result.status.value,
        )

    @staticmethod
    def _workspace_orientation_summary(payload: Mapping[str, object]) -> str:
        """Render verified Workspace facts for the Hungarian Human View."""
        repository = payload.get("repository", {})
        if not isinstance(repository, Mapping):
            repository = {}
        detected = repository.get("detected") is True
        if detected:
            branch = repository.get("branch") or "ismeretlen ág"
            clean = repository.get("clean") is True
            changes = repository.get("changed_entries", 0)
            git_text = f"Git: {branch}; {'tiszta munkakönyvtár' if clean else f'{changes} változás'}"
        else:
            git_text = "Git: nem felismert tároló"
        workspace = payload.get("workspace", "ismeretlen projekt")
        files = payload.get("files_scanned", 0)
        directories = payload.get("directories_scanned", 0)
        documents = payload.get("documents", ())
        entry_points = payload.get("potential_entry_points", ())
        return (
            f"Projektáttekintés: {workspace}\n{git_text}\n"
            f"Feltérképezett fájlok: {files}; könyvtárak: {directories}.\n"
            f"Dokumentumok: {len(documents) if isinstance(documents, (tuple, list)) else 0}; "
            f"lehetséges belépési pontok: {len(entry_points) if isinstance(entry_points, (tuple, list)) else 0}."
        )

    def _ai(self, core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        provider_id = request.provider_id or ""
        model = request.model or ""
        task_context = None
        review_diagnostic: Mapping[str, object] | None = None
        is_remote = core.is_remote_provider(provider_id)
        if request.task_context_review_id is not None:
            if is_remote and not request.approve_remote_transmission:
                return UserInteractionResponse(
                    request.id,
                    request.kind,
                    UserInteractionStatus.FAILED,
                    datetime.now(timezone.utc),
                    "A Workspace Context Pack nem került felhasználásra: a távoli adatküldéshez külön jóváhagyás szükséges.",
                    {
                        "route": "core_task_context_review",
                        "status": "remote_consent_required",
                        "task_context_review_consumed": False,
                    },
                    "remote_transmission_denied",
                )
            review = core.approve_task_context_review(
                request.task_context_review_id, provider_id=provider_id, model=model
            )
            if not review.is_approved or review.review is None:
                return UserInteractionResponse(
                    request.id,
                    request.kind,
                    UserInteractionStatus.FAILED,
                    datetime.now(timezone.utc),
                    "A feladati kontextus jóváhagyása nem érvényes ehhez a providerhez vagy modellhez.",
                    {"route": "core_task_context_review", "status": review.status.value},
                    review.status.value,
                )
            task_context = review.review.pack
            review_diagnostic = review.review.diagnostic()
        context = core.build_verified_core_context(provider_id, model)
        history = self._conversation_history(request)
        interaction = AIInteractionRequest(
            provider_id,
            model,
            context.provider_text(
                request.user_text or "",
                task_context=task_context,
                conversation_history=history,
                input_mode=request.communication_mode.value,
            ),
            request.purpose,
            id=request.id,
        )
        if is_remote:
            summary = RemoteRequestSummary(
                interaction.provider_id,
                interaction.model,
                interaction.id,
                frozenset(
                    {
                        RemoteDataClass.USER_MESSAGE,
                        RemoteDataClass.VERIFIED_SESSION_CONTEXT,
                        *((RemoteDataClass.CONVERSATION_HISTORY,) if history else ()),
                        *( (RemoteDataClass.TASK_CONTEXT,) if task_context is not None else () ),
                    }
                ),
            )
            approval = (
                RemoteTransmissionApproval(interaction.provider_id, interaction.id, summary.data_classes)
                if request.approve_remote_transmission
                else None
            )
            result = core.interact_ai(interaction, remote_summary=summary, remote_approval=approval)
        else:
            result = core.interact_ai(interaction)
        successful = result.status is InteractionStatus.SUCCESS
        result_message = (
            result.content
            if successful and result.content is not None
            else (
                "Az ALL-is-One munkamenete szünetel; az AI-kérés nem küldhető el."
                if result.status is InteractionStatus.SESSION_RESTRICTED
                else f"AI request failed: {result.status.value}."
            )
        )
        context_notice = (
            "Az ellenőrzött Workspace Context Pack erre az egyetlen AI-kérésre felhasználásra került."
            if task_context is not None
            else None
        )
        human_message = f"{context_notice}\n\n{result_message}" if context_notice is not None else result_message
        return UserInteractionResponse(
            request.id,
            request.kind,
            UserInteractionStatus.SUCCESS if successful else UserInteractionStatus.FAILED,
            datetime.now(timezone.utc),
            human_message,
            {
                "provider_id": result.provider_id,
                "model": result.model,
                "purpose": result.purpose.value,
                "interaction_status": result.status.value,
                "content_origin": result.content_origin.value if result.content_origin is not None else None,
                "reason": result.reason,
                "data_route": "remote" if is_remote else "local",
                "remote_consent": "granted" if request.approve_remote_transmission else "not_granted",
                "verified_core_context": context.diagnostic(),
                "task_context_review": review_diagnostic,
                "task_context_review_consumed": task_context is not None,
            },
            None if successful else result.reason or result.status.value,
        )
