"""Deterministic, non-executing Core decision preparation primitives."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping, Protocol
from uuid import uuid4

from Core.Identity.identity import (
    AssuranceLevel,
    AuthenticationContext,
    AuthorizationDecision,
    AuthorizationRequirement,
)
from Core.Identity.security import SecurityDecision
from Platform.event import PlatformEvent


class RequestOrigin(StrEnum):
    """Where an evaluation request originated; identity verification comes later."""

    PLATFORM_EVENT = "platform_event"
    USER = "user"
    SYSTEM = "system"
    AI = "ai"


class ActionImpact(StrEnum):
    """Declared scope of a proposed action, never an execution instruction."""

    NONE = "none"
    LOCAL = "local"
    PERSONAL_DATA = "personal_data"
    EXTERNAL_SYSTEM = "external_system"
    PHYSICAL_ENVIRONMENT = "physical_environment"
    FINANCIAL = "financial"
    IRREVERSIBLE = "irreversible"


class RiskLevel(StrEnum):
    NONE = "none"
    LOW = "low"
    SIGNIFICANT = "significant"


class ApprovalStatus(StrEnum):
    NOT_REQUIRED = "not_required"
    REQUIRED = "required"


class PolicyLevel(StrEnum):
    """Human-meaningful operation policy levels, separate from authentication."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class DecisionStatus(StrEnum):
    NO_ACTION = "no_action"
    PROPOSED = "proposed"
    APPROVAL_REQUIRED = "approval_required"
    UNSUPPORTED = "unsupported"
    INSUFFICIENT_INFORMATION = "insufficient_information"
    IDENTITY_SETUP_REQUIRED = "identity_setup_required"
    AUTHENTICATION_REQUIRED = "authentication_required"
    SESSION_RESTRICTED = "session_restricted"
    NOT_AUTHORIZED = "not_authorized"
    ADULT_APPROVAL_REQUIRED = "adult_approval_required"
    SECURITY_SETUP_REQUIRED = "security_setup_required"
    DEVICE_TRUST_REQUIRED = "device_trust_required"
    DEVICE_NOT_TRUSTED = "device_not_trusted"
    REJECTED = "rejected"
    CONSTITUTIONAL_CONFLICT = "constitutional_conflict"


@dataclass(frozen=True, slots=True)
class EvaluationRequest:
    """A request for assessment, distinct from an observation or command."""

    origin: RequestOrigin
    source: str
    requested_action: str | None = None
    capability: str | None = None
    action_parameters: Mapping[str, str] = field(default_factory=dict)
    operation_kind: str | None = None
    impact: ActionImpact = ActionImpact.NONE
    related_event_id: str | None = None
    authentication: AuthenticationContext | None = None
    authorization_requirement: AuthorizationRequirement = field(
        default_factory=AuthorizationRequirement
    )
    id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        """Freeze the exact requested target so approval cannot drift later."""
        if any(
            not isinstance(key, str)
            or not isinstance(value, str)
            or not key.strip()
            or not value.strip()
            for key, value in self.action_parameters.items()
        ):
            raise ValueError("Action parameters require non-empty string keys and values.")
        object.__setattr__(
            self, "action_parameters", MappingProxyType(dict(self.action_parameters))
        )

    @classmethod
    def from_platform_event(cls, event: PlatformEvent) -> "EvaluationRequest":
        """Make an explicit assessment request from an otherwise factual event."""
        return cls(
            origin=RequestOrigin.PLATFORM_EVENT,
            source=event.source,
            related_event_id=event.id,
        )

    @classmethod
    def from_user_request(
        cls,
        *,
        source: str,
        requested_action: str,
        capability: str,
        impact: ActionImpact = ActionImpact.LOCAL,
        action_parameters: Mapping[str, str] | None = None,
        operation_kind: str | None = None,
        authentication: AuthenticationContext | None = None,
        authorization_requirement: AuthorizationRequirement | None = None,
    ) -> "EvaluationRequest":
        """Represent a user-originated request; user identity is not verified here."""
        return cls(
            origin=RequestOrigin.USER,
            source=source,
            requested_action=requested_action,
            capability=capability,
            impact=impact,
            action_parameters=action_parameters or {},
            operation_kind=operation_kind,
            authentication=authentication,
            authorization_requirement=authorization_requirement or AuthorizationRequirement(),
        )


@dataclass(frozen=True, slots=True)
class PolicyResult:
    allowed: bool
    reason: str
    constitutional_references: tuple[str, ...] = ()
    constitutional_conflict: bool = False
    requirements: "OperationPolicyRequirements | None" = None


@dataclass(frozen=True, slots=True)
class OperationPolicyRequirements:
    """Core-owned policy requirements; this object never authenticates or executes."""

    level: PolicyLevel
    approval_status: ApprovalStatus
    authorization_requirement: AuthorizationRequirement
    requires_active_local_session: bool
    allows_active_owner_session_authorization: bool = False
    requires_fresh_authentication: bool = False
    requires_high_risk_confirmation: bool = False


class OperationPolicyEvaluator:
    """Map declared Operation Contract kinds to the first stable policy ladder.

    The evaluator has no knowledge of paths, applications, credentials or
    integrations.  Unsupported future operations still need their own
    Operation Contract; these rules only define what would be required once
    such a contract exists.
    """

    _LOW_KINDS = frozenset({"reveal", "open", "speak", "window"})
    _MEDIUM_KINDS = frozenset({"read", "create", "modify", "trash", "restore"})
    _HIGH_KINDS = frozenset({"delete", "automate"})

    def evaluate(self, request: EvaluationRequest) -> PolicyResult:
        kind = request.operation_kind
        if kind in self._LOW_KINDS:
            requirements = OperationPolicyRequirements(
                PolicyLevel.LOW,
                ApprovalStatus.NOT_REQUIRED,
                AuthorizationRequirement(),
                False,
            )
        elif kind in self._MEDIUM_KINDS:
            requirements = OperationPolicyRequirements(
                PolicyLevel.MEDIUM,
                ApprovalStatus.REQUIRED,
                AuthorizationRequirement(),
                True,
                allows_active_owner_session_authorization=True,
            )
        elif kind in self._HIGH_KINDS:
            requirements = OperationPolicyRequirements(
                PolicyLevel.HIGH,
                ApprovalStatus.REQUIRED,
                AuthorizationRequirement(AssuranceLevel.HIGH, owner_only=True),
                True,
                requires_fresh_authentication=True,
                requires_high_risk_confirmation=True,
            )
        else:
            return PolicyResult(True, "No registered operation policy applies to this assessment.")
        return PolicyResult(
            True,
            f"The registered operation policy classifies this action as {requirements.level.value}.",
            requirements=requirements,
        )


class PolicyEvaluator(Protocol):
    """Small policy boundary; a fuller policy system requires a later sprint."""

    def evaluate(self, request: EvaluationRequest) -> PolicyResult: ...


class DefaultPolicyEvaluator:
    """Permit assessment while no operational policy set has been adopted."""

    def evaluate(self, request: EvaluationRequest) -> PolicyResult:
        return PolicyResult(True, "No adopted operational policy conflicts with the request.")


class RiskEvaluator:
    """Classify only the declared impact of a requested action."""

    _SIGNIFICANT_IMPACTS = frozenset(
        {
            ActionImpact.PERSONAL_DATA,
            ActionImpact.EXTERNAL_SYSTEM,
            ActionImpact.PHYSICAL_ENVIRONMENT,
            ActionImpact.FINANCIAL,
            ActionImpact.IRREVERSIBLE,
        }
    )

    def evaluate(self, request: EvaluationRequest) -> RiskLevel:
        if request.impact in self._SIGNIFICANT_IMPACTS:
            return RiskLevel.SIGNIFICANT
        if request.impact is ActionImpact.LOCAL:
            return RiskLevel.LOW
        return RiskLevel.NONE


class ApprovalEvaluator:
    """Require approval for constitutionally significant action proposals."""

    def evaluate(self, risk: RiskLevel) -> ApprovalStatus:
        return (
            ApprovalStatus.REQUIRED
            if risk is RiskLevel.SIGNIFICANT
            else ApprovalStatus.NOT_REQUIRED
        )


@dataclass(frozen=True, slots=True)
class ActionProposal:
    """A non-executable recommendation produced by a valid Core decision."""

    request_id: str
    action: str
    capability: str
    approval_status: ApprovalStatus
    parameters: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))


@dataclass(frozen=True, slots=True)
class CoreDecision:
    """An explainable, auditable in-memory decision result."""

    request_id: str
    status: DecisionStatus
    reason: str
    risk: RiskLevel
    approval_status: ApprovalStatus
    constitutional_references: tuple[str, ...]
    authorization: AuthorizationDecision | None = None
    security: SecurityDecision | None = None
    action_proposal: ActionProposal | None = None
    policy_requirements: OperationPolicyRequirements | None = None
    authentication_device_id: str | None = None
    id: str = field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DecisionAuditLog:
    """Ephemeral decision history; persistent audit storage is a later concern."""

    def __init__(self) -> None:
        self._decisions: list[CoreDecision] = []

    def append(self, decision: CoreDecision) -> None:
        self._decisions.append(decision)

    def all(self) -> tuple[CoreDecision, ...]:
        return tuple(self._decisions)

    def clear(self) -> None:
        self._decisions.clear()
