"""Surface-neutral user interaction contract owned by the Core boundary."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping
from uuid import uuid4

from Core.ai_interaction import AIInteractionRequest, InteractionPurpose, InteractionStatus
from Core.remote_provider_security import (
    RemoteDataClass,
    RemoteRequestSummary,
    RemoteTransmissionApproval,
)
from Core.skill_runtime import SkillRequest, SkillStatus

if TYPE_CHECKING:
    from Core.core import Core


class UserInteractionKind(StrEnum):
    STATUS = "status"
    SKILL = "skill"
    AI = "ai"


class UserInteractionView(StrEnum):
    HUMAN = "human"
    DIAGNOSTIC = "diagnostic"


class UserInteractionStatus(StrEnum):
    SUCCESS = "success"
    FAILED = "failed"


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
    source: str = "local_cli"
    id: str = field(default_factory=lambda: str(uuid4()))
    requested_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.source.strip() or self.requested_at.tzinfo is None:
            raise ValueError("User interactions require a source and timezone-aware request time.")
        if any(not key.strip() or not value.strip() for key, value in self.skill_parameters.items()):
            raise ValueError("Skill parameters require non-empty string keys and values.")
        object.__setattr__(self, "skill_parameters", MappingProxyType(dict(self.skill_parameters)))
        if self.kind is UserInteractionKind.STATUS:
            if any((self.skill_id, self.skill_parameters, self.provider_id, self.model, self.user_text, self.approve_remote_transmission)):
                raise ValueError("Status interactions cannot carry Skill or AI parameters.")
        elif self.kind is UserInteractionKind.SKILL:
            if not self.skill_id or not self.skill_id.strip() or any((self.provider_id, self.model, self.user_text, self.approve_remote_transmission)):
                raise ValueError("Skill interactions require an explicit Skill identifier and optional Skill parameters only.")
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

    def __post_init__(self) -> None:
        if self.completed_at.tzinfo is None or not self.human_message.strip():
            raise ValueError("User interaction responses require a message and timezone-aware completion time.")
        object.__setattr__(self, "diagnostic", MappingProxyType(dict(self.diagnostic)))


class UserInteractionService:
    """Route only explicit requests through existing Core public boundaries."""

    def handle(self, core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        if request.kind is UserInteractionKind.STATUS:
            return self._status(core, request)
        if request.kind is UserInteractionKind.SKILL:
            return self._skill(core, request)
        routed = self._core_query(core, request)
        if routed is not None:
            return routed
        return self._ai(core, request)

    @staticmethod
    def _core_query(core: "Core", request: UserInteractionRequest) -> UserInteractionResponse | None:
        """Route a small, explicit set of system questions to verified Core sources.

        This first router is deliberately deterministic and narrow. Ambiguous
        language remains an explicit AI request rather than being guessed as a
        privileged system query.
        """
        text = (request.user_text or "").casefold()
        is_system_question = "all-is-one" in text or "rendszer" in text
        if not is_system_question:
            return None
        asks_capabilities = any(phrase in text for phrase in ("képesség", "mit tud", "képes"))
        asks_status = any(phrase in text for phrase in ("státusz", "állapot", "status"))
        asks_providers = any(phrase in text for phrase in ("melyik ai", "elérhető modell", "modellek", "provider"))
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
    def _ai(core: "Core", request: UserInteractionRequest) -> UserInteractionResponse:
        provider_id = request.provider_id or ""
        model = request.model or ""
        context = core.build_verified_core_context(provider_id, model)
        interaction = AIInteractionRequest(
            provider_id,
            model,
            context.provider_text(request.user_text or ""),
            request.purpose,
            id=request.id,
        )
        is_remote = core.is_remote_provider(interaction.provider_id)
        if is_remote:
            summary = RemoteRequestSummary(
                interaction.provider_id,
                interaction.model,
                interaction.id,
                frozenset({RemoteDataClass.USER_MESSAGE, RemoteDataClass.VERIFIED_SESSION_CONTEXT}),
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
        human_message = (
            result.content
            if successful and result.content is not None
            else (
                "Az ALL-is-One munkamenete szünetel; az AI-kérés nem küldhető el."
                if result.status is InteractionStatus.SESSION_RESTRICTED
                else f"AI request failed: {result.status.value}."
            )
        )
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
            },
            None if successful else result.reason or result.status.value,
        )
