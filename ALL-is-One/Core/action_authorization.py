"""Explicit, one-use Core authorisations for later external action execution.

This module deliberately does not execute anything.  It turns an already
evaluated Core decision plus an explicit user approval into a short-lived,
single-use authorisation that a future Integration must present before it
performs a technical action.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4

from Core.decision import CoreDecision, DecisionStatus


class ActionAuthorizationStatus(StrEnum):
    """Outcome of issuing or consuming an approved action."""

    ISSUED = "issued"
    CONSUMABLE = "consumable"
    DECISION_NOT_EXECUTABLE = "decision_not_executable"
    APPROVAL_MISMATCH = "approval_mismatch"
    APPROVER_MISMATCH = "approver_mismatch"
    ALREADY_CONSUMED = "already_consumed"
    NOT_FOUND = "not_found"
    EXPIRED = "expired"
    HIGH_RISK_CONFIRMATION_REQUIRED = "high_risk_confirmation_required"
    FRESH_AUTHENTICATION_REQUIRED = "fresh_authentication_required"
    SESSION_SCOPE_NOT_APPLICABLE = "session_scope_not_applicable"
    OWNER_SESSION_UNAVAILABLE = "owner_session_unavailable"


@dataclass(frozen=True, slots=True)
class ExplicitActionApproval:
    """A typed record of a user's explicit approval for one Core decision.

    This is not itself an authentication mechanism.  It is deliberately kept
    separate so a later Interaction adapter can supply stronger, platform-native
    proof without changing the action-execution contract.
    """

    decision_id: str
    approver_identity_id: str
    source: str
    approved_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not all(value.strip() for value in (self.decision_id, self.approver_identity_id, self.source)):
            raise ValueError("Explicit action approval requires a decision, approver and source.")
        if self.approved_at.tzinfo is None:
            raise ValueError("Action approval time must be timezone-aware.")


@dataclass(frozen=True, slots=True)
class ApprovedAction:
    """A short-lived, Core-issued permission; it is not an execution command."""

    id: str
    decision_id: str
    request_id: str
    action: str
    capability: str
    approval_id: str
    issued_at: datetime
    expires_at: datetime
    parameters: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))


@dataclass(frozen=True, slots=True)
class ActionAuthorizationResult:
    """Explainable result of the authorisation boundary, with no side effect."""

    status: ActionAuthorizationStatus
    reason: str
    approved_action: ApprovedAction | None = None


class ApprovedActionService:
    """Issue and consume in-memory, single-use action authorisations.

    The service has no Integration dependency and does not know how an action is
    carried out.  A later Finder, Git or VS Code Integration must ask the Core
    to consume an authorisation before acting, then return its result through a
    later execution-audit boundary.
    """

    DEFAULT_TTL = timedelta(minutes=5)

    def __init__(self, *, ttl: timedelta | None = None) -> None:
        self._ttl = ttl or self.DEFAULT_TTL
        if self._ttl <= timedelta(0):
            raise ValueError("Action authorisation TTL must be positive.")
        self._issued: dict[str, ApprovedAction] = {}
        self._consumed: set[str] = set()

    def issue(
        self,
        decision: CoreDecision,
        approval: ExplicitActionApproval,
        *,
        now: datetime | None = None,
    ) -> ActionAuthorizationResult:
        """Create an authorisation only for a decision the Core proposed."""
        if approval.decision_id != decision.id:
            return ActionAuthorizationResult(
                ActionAuthorizationStatus.APPROVAL_MISMATCH,
                "The explicit approval does not belong to this Core decision.",
            )
        if decision.status not in (DecisionStatus.PROPOSED, DecisionStatus.APPROVAL_REQUIRED) or decision.action_proposal is None:
            return ActionAuthorizationResult(
                ActionAuthorizationStatus.DECISION_NOT_EXECUTABLE,
                "Only a proposed Core action can receive an execution authorisation.",
            )
        identity = decision.authorization.identity if decision.authorization is not None else None
        if identity is None or identity.id != approval.approver_identity_id:
            return ActionAuthorizationResult(
                ActionAuthorizationStatus.APPROVER_MISMATCH,
                "The approving identity does not match the identity authorised for this decision.",
            )
        issued_at = now or datetime.now(timezone.utc)
        if issued_at.tzinfo is None:
            raise ValueError("Action authorisation issue time must be timezone-aware.")
        proposal = decision.action_proposal
        action = ApprovedAction(
            str(uuid4()),
            decision.id,
            decision.request_id,
            proposal.action,
            proposal.capability,
            approval.id,
            issued_at,
            issued_at + self._ttl,
            proposal.parameters,
        )
        self._issued[action.id] = action
        return ActionAuthorizationResult(
            ActionAuthorizationStatus.ISSUED,
            "The Core issued a short-lived, single-use execution authorisation.",
            action,
        )

    def consume(self, action_id: str, *, now: datetime | None = None) -> ActionAuthorizationResult:
        """Mark one authorised action consumed before a future Integration acts."""
        action = self._issued.get(action_id)
        if action is None:
            return ActionAuthorizationResult(
                ActionAuthorizationStatus.NOT_FOUND,
                "No Core-issued action authorisation has this identifier.",
            )
        if action.id in self._consumed:
            return ActionAuthorizationResult(
                ActionAuthorizationStatus.ALREADY_CONSUMED,
                "This action authorisation was already consumed and cannot be reused.",
            )
        moment = now or datetime.now(timezone.utc)
        if moment.tzinfo is None:
            raise ValueError("Action authorisation consume time must be timezone-aware.")
        if moment >= action.expires_at:
            return ActionAuthorizationResult(
                ActionAuthorizationStatus.EXPIRED,
                "This action authorisation expired before an Integration consumed it.",
            )
        self._consumed.add(action.id)
        return ActionAuthorizationResult(
            ActionAuthorizationStatus.CONSUMABLE,
            "The action authorisation is valid for this one Integration attempt.",
            action,
        )

    def get(self, action_id: str) -> ApprovedAction | None:
        """Return a previously issued authorisation without changing its state."""
        return self._issued.get(action_id)

    def is_consumed(self, action_id: str) -> bool:
        """Reveal whether the one-use boundary has already been crossed."""
        return action_id in self._consumed

    def clear(self) -> None:
        """Discard ephemeral authorisations when the Core stops."""
        self._issued.clear()
        self._consumed.clear()
