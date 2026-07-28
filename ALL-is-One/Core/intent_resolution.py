"""Core-side resolution of a CanonicalIntent against verified Platform facts.

Resolution establishes only whether a previously normalized intent has zero,
one or several currently visible local targets.  It is deliberately separate
from operation construction, Policy, approval and execution.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Mapping

from Core.canonical_intent import CanonicalIntent, CanonicalIntentKind
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


class IntentResolutionStatus(StrEnum):
    """A resolution outcome is information, not a permission."""

    NOT_ACTIONABLE = "not_actionable"
    NOT_FOUND = "not_found"
    RESOLVED = "resolved"
    AMBIGUOUS = "ambiguous"


class VerifiedIntentTargetKind(StrEnum):
    LOCAL_RESOURCE = "local_resource"
    VERIFIED_APPLICATION = "verified_application"


@dataclass(frozen=True, slots=True)
class VerifiedIntentTarget:
    """One Core-local target backed by a current Platform discovery fact.

    ``reference`` stays inside the Core decision chain.  ``describe()`` never
    emits it, so a language provider or later UI cannot receive an absolute
    path merely from an intent-resolution result.
    """

    kind: VerifiedIntentTargetKind
    display_name: str
    reference: str
    resource_kind: LocalResourceKind | None = None

    def __post_init__(self) -> None:
        if not self.display_name.strip() or not self.reference.strip():
            raise ValueError("A verified intent target requires a name and local reference.")
        if self.kind is VerifiedIntentTargetKind.LOCAL_RESOURCE and self.resource_kind is None:
            raise ValueError("A local resource target requires its discovered resource kind.")
        if self.kind is VerifiedIntentTargetKind.VERIFIED_APPLICATION and self.resource_kind is not None:
            raise ValueError("An application target cannot declare a resource kind.")

    def describe(self) -> dict[str, str | None]:
        """Expose only a user-facing, path-free target description."""
        return {
            "kind": self.kind.value,
            "display_name": self.display_name,
            "resource_kind": self.resource_kind.value if self.resource_kind else None,
        }


@dataclass(frozen=True, slots=True)
class IntentResolution:
    """A bounded outcome for one CanonicalIntent and current Platform facts."""

    intent: CanonicalIntent
    status: IntentResolutionStatus
    candidates: tuple[VerifiedIntentTarget, ...] = ()

    def __post_init__(self) -> None:
        count = len(self.candidates)
        if self.status is IntentResolutionStatus.RESOLVED and count != 1:
            raise ValueError("A resolved intent requires exactly one verified target.")
        if self.status is IntentResolutionStatus.AMBIGUOUS and count < 2:
            raise ValueError("An ambiguous intent requires at least two verified targets.")
        if self.status in {IntentResolutionStatus.NOT_FOUND, IntentResolutionStatus.NOT_ACTIONABLE} and count:
            raise ValueError("A non-resolved intent cannot expose verified targets.")

    def describe(self) -> dict[str, object]:
        """Return only safe selection information; never a local reference."""
        return {
            "intent_id": self.intent.intent_id,
            "status": self.status.value,
            "candidates": tuple(candidate.describe() for candidate in self.candidates),
        }


class IntentResolutionService:
    """Resolve only supported canonical kinds against supplied discovery facts."""

    def resolve(
        self,
        intent: CanonicalIntent,
        *,
        resource_candidates: tuple[LocalResourceCandidate, ...] = (),
        application_candidates: tuple[Mapping[str, str], ...] = (),
    ) -> IntentResolution:
        if intent.kind is CanonicalIntentKind.UNKNOWN:
            return IntentResolution(intent, IntentResolutionStatus.NOT_ACTIONABLE)
        if intent.kind in {
            CanonicalIntentKind.REVEAL_LOCAL_RESOURCE,
            CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE,
        }:
            targets = self._resource_targets(intent, resource_candidates)
        elif intent.kind is CanonicalIntentKind.OPEN_VERIFIED_APPLICATION:
            targets = self._application_targets(application_candidates)
        else:
            return IntentResolution(intent, IntentResolutionStatus.NOT_ACTIONABLE)
        return self._outcome(intent, targets)

    @staticmethod
    def _resource_targets(
        intent: CanonicalIntent, candidates: tuple[LocalResourceCandidate, ...]
    ) -> tuple[VerifiedIntentTarget, ...]:
        allowed = tuple(
            candidate
            for candidate in candidates
            if intent.kind is not CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE
            or candidate.kind is LocalResourceKind.DIRECTORY
        )
        return tuple(
            VerifiedIntentTarget(
                VerifiedIntentTargetKind.LOCAL_RESOURCE,
                candidate.display_name,
                candidate.absolute_path,
                candidate.kind,
            )
            for candidate in allowed
        )

    @staticmethod
    def _application_targets(candidates: tuple[Mapping[str, str], ...]) -> tuple[VerifiedIntentTarget, ...]:
        targets: list[VerifiedIntentTarget] = []
        for candidate in candidates:
            name, path = candidate.get("name"), candidate.get("path")
            if isinstance(name, str) and name.strip() and isinstance(path, str) and path.strip():
                targets.append(
                    VerifiedIntentTarget(VerifiedIntentTargetKind.VERIFIED_APPLICATION, name, path)
                )
        return tuple(targets)

    @staticmethod
    def _outcome(intent: CanonicalIntent, targets: tuple[VerifiedIntentTarget, ...]) -> IntentResolution:
        if not targets:
            return IntentResolution(intent, IntentResolutionStatus.NOT_FOUND)
        if len(targets) == 1:
            return IntentResolution(intent, IntentResolutionStatus.RESOLVED, targets)
        return IntentResolution(intent, IntentResolutionStatus.AMBIGUOUS, targets)
