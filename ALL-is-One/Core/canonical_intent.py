"""Core-owned canonical representation of an untrusted user intent.

Natural language, voice transcripts and AI-provider translations are input to
the Core, never authority.  This module turns a declared *claim* into the
small, platform-neutral vocabulary that later resource validation,
Operation Contracts and Policy can consume.

A :class:`CanonicalIntent` is deliberately not an operation request, an
approval, a capability or an execution instruction.  It contains no file
path, command, credential or original user wording and is intended to remain
ephemeral until a future task/session boundary explicitly defines retention.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4

from Core.intent_translation import LocalIntentKind, TranslatedLocalIntent


class CanonicalIntentKind(StrEnum):
    """The Core's current, deliberately small action-neutral vocabulary."""

    UNKNOWN = "unknown"
    REVEAL_LOCAL_RESOURCE = "reveal_local_resource"
    OPEN_LOCAL_RESOURCE_IN_VSCODE = "open_local_resource_in_vscode"
    OPEN_VERIFIED_APPLICATION = "open_verified_application"


class IntentClaimOrigin(StrEnum):
    """Where the untrusted claim came from, without retaining its raw content."""

    PROVIDER_TRANSLATION = "provider_translation"
    DETERMINISTIC_INTERACTION = "deterministic_interaction"
    VOICE_TRANSCRIPT = "voice_transcript"


@dataclass(frozen=True, slots=True)
class CanonicalIntent:
    """One bounded Core representation of a requested outcome.

    ``target_label`` is only an opaque, user-facing label.  It is not a local
    path and must still be resolved against Platform-discovered facts before
    an Operation Request may be proposed.
    """

    kind: CanonicalIntentKind
    target_label: str | None
    origin: IntentClaimOrigin
    provider_id: str | None = None
    model_id: str | None = None
    intent_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        target = self.target_label.strip() if isinstance(self.target_label, str) else None
        if target is not None and (not target or target.startswith("/") or "/" in target or "\\" in target):
            raise ValueError("A canonical intent target must be a non-path local label.")
        if self.kind is CanonicalIntentKind.UNKNOWN:
            if target is not None:
                raise ValueError("An unknown intent cannot name a target.")
        elif target is None:
            raise ValueError("A recognized canonical intent requires a target label.")
        if self.origin is IntentClaimOrigin.PROVIDER_TRANSLATION:
            if not self.provider_id or not self.provider_id.strip() or not self.model_id or not self.model_id.strip():
                raise ValueError("A provider-derived intent requires provider and model provenance.")
        elif self.provider_id is not None or self.model_id is not None:
            raise ValueError("Only a provider-derived intent may contain provider provenance.")
        object.__setattr__(self, "target_label", target)

    def describe(self) -> dict[str, str | None]:
        """Return safe structural diagnostics, never an approval or command."""
        return {
            "intent_id": self.intent_id,
            "kind": self.kind.value,
            "target_label": self.target_label,
            "origin": self.origin.value,
            "provider_id": self.provider_id,
            "model_id": self.model_id,
            "created_at": self.created_at.isoformat(),
        }


class CanonicalIntentService:
    """Normalize a bounded claim; it never resolves, approves or executes it."""

    _KIND_MAP = {
        LocalIntentKind.UNKNOWN: CanonicalIntentKind.UNKNOWN,
        LocalIntentKind.REVEAL_IN_FINDER: CanonicalIntentKind.REVEAL_LOCAL_RESOURCE,
        LocalIntentKind.OPEN_IN_VSCODE: CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE,
        LocalIntentKind.OPEN_APPLICATION: CanonicalIntentKind.OPEN_VERIFIED_APPLICATION,
    }

    def from_provider_claim(
        self, claim: TranslatedLocalIntent, *, provider_id: str, model_id: str
    ) -> CanonicalIntent:
        """Convert one already-parsed provider claim to a Core representation."""
        if not isinstance(claim, TranslatedLocalIntent):
            raise TypeError("Canonical intent requires a parsed translated intent claim.")
        return CanonicalIntent(
            kind=self._KIND_MAP[claim.kind],
            target_label=claim.target_name,
            origin=IntentClaimOrigin.PROVIDER_TRANSLATION,
            provider_id=provider_id.strip(),
            model_id=model_id.strip(),
        )

    def from_deterministic_local_claim(
        self, claim: TranslatedLocalIntent, *, origin: IntentClaimOrigin = IntentClaimOrigin.DETERMINISTIC_INTERACTION
    ) -> CanonicalIntent:
        """Normalize a non-provider claim without inventing provider provenance."""
        if origin is IntentClaimOrigin.PROVIDER_TRANSLATION:
            raise ValueError("Provider claims must use from_provider_claim().")
        if not isinstance(claim, TranslatedLocalIntent):
            raise TypeError("Canonical intent requires a parsed translated intent claim.")
        return CanonicalIntent(
            kind=self._KIND_MAP[claim.kind],
            target_label=claim.target_name,
            origin=origin,
        )
