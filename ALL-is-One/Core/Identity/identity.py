"""In-memory, device-independent identity and authorisation model."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import IntEnum, StrEnum
from types import MappingProxyType
from uuid import uuid4
class UserRole(StrEnum):
    OWNER = "owner"
    AUTHORIZED_ADULT = "authorized_adult"
    MINOR = "minor"
    UNVERIFIED = "unverified"


class AssuranceLevel(IntEnum):
    """Strength of an external authentication result, not biometric data."""

    NONE = 0
    LOW = 1
    HIGH = 2


class RecoveryPlanState(StrEnum):
    NOT_CONFIGURED = "not_configured"
    CONFIGURED = "configured"


class AuthorizationStatus(StrEnum):
    PERMITTED = "permitted"
    IDENTITY_SETUP_REQUIRED = "identity_setup_required"
    AUTHENTICATION_REQUIRED = "authentication_required"
    NOT_AUTHORIZED = "not_authorized"
    ADULT_APPROVAL_REQUIRED = "adult_approval_required"


@dataclass(frozen=True, slots=True)
class UserIdentity:
    """A local ALL-is-One user identity, independent of an OS account."""

    id: str
    display_name: str
    role: UserRole


@dataclass(frozen=True, slots=True)
class AuthenticationContext:
    """An authentication result supplied by a future platform-native adapter."""

    identity_id: str
    assurance: AssuranceLevel
    device_id: str | None = None


@dataclass(frozen=True, slots=True)
class AuthorizationRequirement:
    """Authorization constraints declared for an evaluation request."""

    minimum_assurance: AssuranceLevel = AssuranceLevel.LOW
    owner_only: bool = False


@dataclass(frozen=True, slots=True)
class AuthorizationDecision:
    status: AuthorizationStatus
    reason: str
    identity: UserIdentity | None = None


class IdentityRegistry:
    """Runtime-only owner and user registry; persistence arrives in a later sprint."""

    def __init__(
        self,
        owner: UserIdentity | None = None,
        users: Mapping[str, UserIdentity] | None = None,
        recovery_plan_state: RecoveryPlanState = RecoveryPlanState.NOT_CONFIGURED,
    ) -> None:
        if owner is not None and owner.role is not UserRole.OWNER:
            raise ValueError("The initial owner must have the OWNER role.")
        self._owner = owner
        self._users = dict(users or {})
        if owner is not None:
            self._users[owner.id] = owner
        self._recovery_plan_state = recovery_plan_state

    @classmethod
    def unconfigured(cls) -> "IdentityRegistry":
        return cls()

    @classmethod
    def initialize_owner(cls, display_name: str) -> "IdentityRegistry":
        if not display_name.strip():
            raise ValueError("The initial owner requires a display name.")
        owner = UserIdentity(str(uuid4()), display_name, UserRole.OWNER)
        return cls(owner=owner)

    @property
    def is_configured(self) -> bool:
        return self._owner is not None

    @property
    def owner(self) -> UserIdentity:
        if self._owner is None:
            raise RuntimeError("The owner identity has not been initialised.")
        return self._owner

    @property
    def recovery_plan_state(self) -> RecoveryPlanState:
        return self._recovery_plan_state

    def set_recovery_plan_configured(self) -> None:
        """Record only the plan state; recovery mechanisms are not implemented here."""
        if not self.is_configured:
            raise RuntimeError("Recovery planning requires an initial owner identity.")
        self._recovery_plan_state = RecoveryPlanState.CONFIGURED

    def register_user(self, display_name: str, role: UserRole) -> UserIdentity:
        """Add a local user; ownership transfer is intentionally not supported here."""
        if not self.is_configured:
            raise RuntimeError("User registration requires an initial owner identity.")
        if role is UserRole.OWNER:
            raise ValueError("Owner transfer requires a separate verified process.")
        if not display_name.strip():
            raise ValueError("A user requires a display name.")
        identity = UserIdentity(str(uuid4()), display_name, role)
        self._users[identity.id] = identity
        return identity

    def get(self, identity_id: str) -> UserIdentity | None:
        return self._users.get(identity_id)

    def all(self) -> Mapping[str, UserIdentity]:
        return MappingProxyType(dict(self._users))


class AuthorizationEvaluator:
    """Apply role and assurance boundaries without authenticating anyone itself."""

    def evaluate(
        self,
        registry: IdentityRegistry,
        authentication: AuthenticationContext | None,
        requirement: AuthorizationRequirement,
        significant: bool,
    ) -> AuthorizationDecision:
        if not registry.is_configured:
            return AuthorizationDecision(
                AuthorizationStatus.IDENTITY_SETUP_REQUIRED,
                "An owner identity must be initialised before user actions can be authorised.",
            )
        if authentication is None:
            return AuthorizationDecision(
                AuthorizationStatus.AUTHENTICATION_REQUIRED,
                "An authenticated ALL-is-One user is required for this action proposal.",
            )
        identity = registry.get(authentication.identity_id)
        if identity is None:
            return AuthorizationDecision(
                AuthorizationStatus.AUTHENTICATION_REQUIRED,
                "The presented identity is not registered in this ALL-is-One instance.",
            )
        if identity.role is UserRole.UNVERIFIED:
            return AuthorizationDecision(
                AuthorizationStatus.NOT_AUTHORIZED,
                "An unverified user cannot authorise an action proposal.",
                identity,
            )
        if requirement.owner_only and identity.role is not UserRole.OWNER:
            return AuthorizationDecision(
                AuthorizationStatus.NOT_AUTHORIZED,
                "This proposal is reserved for the owner identity.",
                identity,
            )
        if authentication.assurance < self._required_assurance(requirement, significant):
            return AuthorizationDecision(
                AuthorizationStatus.AUTHENTICATION_REQUIRED,
                "The current authentication assurance is insufficient for this proposal.",
                identity,
            )
        if identity.role is UserRole.MINOR and significant:
            return AuthorizationDecision(
                AuthorizationStatus.ADULT_APPROVAL_REQUIRED,
                "A significant proposal initiated by a minor requires an authorised adult.",
                identity,
            )
        return AuthorizationDecision(
            AuthorizationStatus.PERMITTED,
            "The identity role and authentication assurance meet this proposal's boundary.",
            identity,
        )

    @staticmethod
    def _required_assurance(
        requirement: AuthorizationRequirement, significant: bool
    ) -> AssuranceLevel:
        if significant or requirement.owner_only:
            return max(requirement.minimum_assurance, AssuranceLevel.HIGH)
        return requirement.minimum_assurance
