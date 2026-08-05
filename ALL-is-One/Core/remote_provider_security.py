"""Security boundary for explicit, reviewable remote AI-provider use.

This module deliberately holds no credential material and makes no network
requests. It prepares the policy and evidence contract used by a future
remote provider adapter.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping, Protocol


class RemoteDataClass(StrEnum):
    """Named data categories; the Core never infers permission from content."""

    USER_MESSAGE = "user_message"
    CONVERSATION_HISTORY = "conversation_history"
    VERIFIED_SESSION_CONTEXT = "verified_session_context"
    VERIFIED_PLATFORM_CONTEXT = "verified_platform_context"
    TASK_CONTEXT = "task_context"
    MEMORY = "memory"
    LOCAL_FILE = "local_file"
    PROJECT_WORKSPACE = "project_workspace"


class RemoteAuthorizationStatus(StrEnum):
    PERMITTED = "permitted"
    PROVIDER_NOT_CONFIGURED = "provider_not_configured"
    CREDENTIAL_NOT_AVAILABLE = "credential_not_available"
    CONSENT_REQUIRED = "consent_required"
    DATA_CLASS_NOT_PERMITTED = "data_class_not_permitted"
    MODEL_NOT_PERMITTED = "model_not_permitted"


class RemoteCredentialPresence(Protocol):
    """Presence-only view used by Security; credentials never enter the Core."""

    def has_credential(self, provider_id: str) -> bool: ...


@dataclass(frozen=True, slots=True)
class RemoteProviderProfile:
    """Non-secret provider identity and explicit model policy."""

    provider_id: str
    endpoint: str
    organization_id: str | None = None
    project_id: str | None = None
    permitted_models: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.endpoint.strip():
            raise ValueError("A remote provider profile requires an id and endpoint.")
        if any(not model.strip() for model in self.permitted_models):
            raise ValueError("Remote provider model policy cannot contain blank names.")

    def permits_model(self, model: str) -> bool:
        return bool(model.strip()) and (not self.permitted_models or model in self.permitted_models)


@dataclass(frozen=True, slots=True)
class RemoteTransmissionApproval:
    """An explicit, single-request user consent; this is not user authentication."""

    provider_id: str
    request_id: str
    permitted_data: frozenset[RemoteDataClass]
    granted_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.request_id.strip():
            raise ValueError("Remote consent requires a provider and request identifier.")
        if self.granted_at.tzinfo is None:
            raise ValueError("Remote consent time must be timezone-aware.")


@dataclass(frozen=True, slots=True)
class RemoteRequestSummary:
    """Non-content evidence of what a remote request would contain."""

    provider_id: str
    model: str
    request_id: str
    data_classes: frozenset[RemoteDataClass]

    def __post_init__(self) -> None:
        if not self.provider_id.strip() or not self.model.strip() or not self.request_id.strip():
            raise ValueError("Remote request summaries require provider, model and request id.")


@dataclass(frozen=True, slots=True)
class RemoteTransmissionDecision:
    status: RemoteAuthorizationStatus
    reason: str
    summary: RemoteRequestSummary
    profile: RemoteProviderProfile | None = None

    @property
    def is_permitted(self) -> bool:
        return self.status is RemoteAuthorizationStatus.PERMITTED

    def diagnostic(self) -> Mapping[str, object]:
        """Return a safe, content-free explanation for CLI or later UI surfaces."""
        return MappingProxyType(
            {
                "destination": self.summary.provider_id,
                "model": self.summary.model,
                "route": "remote",
                "contains": tuple(item.value for item in sorted(self.summary.data_classes, key=str)),
                "consent": "granted" if self.is_permitted else "not_granted",
                "status": self.status.value,
                "reason": self.reason,
                "endpoint": self.profile.endpoint if self.profile is not None else None,
                "organization_id": self.profile.organization_id if self.profile is not None else None,
                "project_id": self.profile.project_id if self.profile is not None else None,
            }
        )


class RemoteProviderSecurityService:
    """Evaluate a remote transmission without exposing secrets or sending data."""

    _DEFAULT_PERMITTED_DATA = frozenset(
        {
            RemoteDataClass.USER_MESSAGE,
            RemoteDataClass.CONVERSATION_HISTORY,
            RemoteDataClass.VERIFIED_SESSION_CONTEXT,
            RemoteDataClass.VERIFIED_PLATFORM_CONTEXT,
            RemoteDataClass.TASK_CONTEXT,
        }
    )

    def __init__(
        self,
        profiles: tuple[RemoteProviderProfile, ...] = (),
        *,
        credential_presence: RemoteCredentialPresence | None = None,
        permitted_data: frozenset[RemoteDataClass] | None = None,
    ) -> None:
        self._profiles = {profile.provider_id: profile for profile in profiles}
        if len(self._profiles) != len(profiles):
            raise ValueError("Remote provider identifiers must be unique.")
        self._credential_presence = credential_presence
        self._permitted_data = permitted_data or self._DEFAULT_PERMITTED_DATA

    @property
    def profiles(self) -> tuple[RemoteProviderProfile, ...]:
        return tuple(self._profiles.values())

    def evaluate(
        self,
        summary: RemoteRequestSummary,
        approval: RemoteTransmissionApproval | None,
    ) -> RemoteTransmissionDecision:
        profile = self._profiles.get(summary.provider_id)
        if profile is None:
            return RemoteTransmissionDecision(
                RemoteAuthorizationStatus.PROVIDER_NOT_CONFIGURED,
                "No remote provider profile is configured for this destination.",
                summary,
            )
        if not profile.permits_model(summary.model):
            return RemoteTransmissionDecision(
                RemoteAuthorizationStatus.MODEL_NOT_PERMITTED,
                "The selected model is outside the explicit provider model policy.",
                summary,
                profile,
            )
        if self._credential_presence is None or not self._credential_presence.has_credential(summary.provider_id):
            return RemoteTransmissionDecision(
                RemoteAuthorizationStatus.CREDENTIAL_NOT_AVAILABLE,
                "No credential is available through the configured platform secret store.",
                summary,
                profile,
            )
        if not summary.data_classes.issubset(self._permitted_data):
            return RemoteTransmissionDecision(
                RemoteAuthorizationStatus.DATA_CLASS_NOT_PERMITTED,
                "The request contains a data category not permitted for remote transmission.",
                summary,
                profile,
            )
        if (
            approval is None
            or approval.provider_id != summary.provider_id
            or approval.request_id != summary.request_id
            or not summary.data_classes.issubset(approval.permitted_data)
        ):
            return RemoteTransmissionDecision(
                RemoteAuthorizationStatus.CONSENT_REQUIRED,
                "An explicit consent matching this remote request and its data classes is required.",
                summary,
                profile,
            )
        return RemoteTransmissionDecision(
            RemoteAuthorizationStatus.PERMITTED,
            "The remote request has a configured provider, available credential and explicit consent.",
            summary,
            profile,
        )
