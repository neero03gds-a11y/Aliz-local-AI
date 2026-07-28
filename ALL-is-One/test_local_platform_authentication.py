from __future__ import annotations

from Core.Identity.identity import IdentityRegistry
from Core.Identity.local_platform_authentication import (
    LocalPlatformAuthenticationService,
    LocalPlatformAuthenticationStatus,
    LocalPlatformOwnerBindingService,
    LocalPlatformPrincipal,
)
from Core.session_safety import SessionSafetyService
from Core.storage import StorageService
from test_local_owner_identity import InMemoryBackend


class FixedPrincipalReader:
    def __init__(self, principal: LocalPlatformPrincipal | None = None, error: str | None = None) -> None:
        self.principal = principal
        self.error = error

    def read(self) -> LocalPlatformPrincipal:
        if self.error is not None:
            raise RuntimeError(self.error)
        assert self.principal is not None
        return self.principal


def _configured_service() -> tuple[IdentityRegistry, LocalPlatformOwnerBindingService, SessionSafetyService]:
    backend = InMemoryBackend()
    storage = StorageService(backend)
    storage.open(create=True)
    identities = IdentityRegistry.initialize_owner("Gábor")
    return identities, LocalPlatformOwnerBindingService(storage), SessionSafetyService()


def test_explicit_binding_derives_low_assurance_only_for_matching_platform_principal() -> None:
    identities, bindings, session_safety = _configured_service()
    principal = LocalPlatformPrincipal("macos", "opaque-generated-uid", "test")
    bindings.bind(identities.owner, principal)
    session_safety.resume("test")

    result = LocalPlatformAuthenticationService(
        identities, bindings, FixedPrincipalReader(principal), session_safety
    ).inspect()

    assert result.status is LocalPlatformAuthenticationStatus.ACTIVE
    assert result.authentication is not None
    assert result.authentication.identity_id == identities.owner.id
    assert result.authentication.assurance.value == 1
    assert "low" in result.reason.lower()


def test_mismatching_platform_principal_never_receives_an_authentication_context() -> None:
    identities, bindings, session_safety = _configured_service()
    bindings.bind(identities.owner, LocalPlatformPrincipal("macos", "owner-a", "test"))
    session_safety.resume("test")

    result = LocalPlatformAuthenticationService(
        identities,
        bindings,
        FixedPrincipalReader(LocalPlatformPrincipal("macos", "owner-b", "test")),
        session_safety,
    ).inspect()

    assert result.status is LocalPlatformAuthenticationStatus.PRINCIPAL_MISMATCH
    assert result.authentication is None


def test_restricted_all_is_one_session_blocks_a_matching_platform_principal() -> None:
    identities, bindings, session_safety = _configured_service()
    principal = LocalPlatformPrincipal("macos", "owner-a", "test")
    bindings.bind(identities.owner, principal)
    session_safety.restrict("test")

    result = LocalPlatformAuthenticationService(
        identities, bindings, FixedPrincipalReader(principal), session_safety
    ).inspect()

    assert result.status is LocalPlatformAuthenticationStatus.RESTRICTED
    assert result.authentication is None


def test_binding_is_immutable_after_explicit_setup() -> None:
    identities, bindings, _ = _configured_service()
    bindings.bind(identities.owner, LocalPlatformPrincipal("macos", "owner-a", "test"))
    try:
        bindings.bind(identities.owner, LocalPlatformPrincipal("macos", "owner-b", "test"))
    except RuntimeError as error:
        assert "already configured" in str(error)
    else:
        raise AssertionError("An explicit owner binding must not be silently replaced.")


def test_unverified_unlock_state_never_derives_an_owner_authentication_context() -> None:
    identities, bindings, session_safety = _configured_service()
    principal = LocalPlatformPrincipal("macos", "owner-a", "test")
    bindings.bind(identities.owner, principal)

    result = LocalPlatformAuthenticationService(
        identities, bindings, FixedPrincipalReader(principal), session_safety
    ).inspect()

    assert result.status is LocalPlatformAuthenticationStatus.SESSION_UNVERIFIED
    assert result.authentication is None
