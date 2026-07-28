from __future__ import annotations

from Core.canonical_intent import CanonicalIntentService, IntentClaimOrigin
from Core.intent_resolution import IntentResolutionService, IntentResolutionStatus
from Core.intent_translation import LocalIntentKind, TranslatedLocalIntent
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


def _intent(kind: LocalIntentKind, target: str | None):
    return CanonicalIntentService().from_deterministic_local_claim(
        TranslatedLocalIntent(kind, target), origin=IntentClaimOrigin.DETERMINISTIC_INTERACTION
    )


def test_resource_resolution_returns_one_verified_target_without_exposing_its_path() -> None:
    resolution = IntentResolutionService().resolve(
        _intent(LocalIntentKind.REVEAL_IN_FINDER, "ALL-is-One_Project"),
        resource_candidates=(
            LocalResourceCandidate(
                "ALL-is-One_Project",
                "/Users/example/ALL-is-One_Project",
                "ALL-is-One_Project",
                LocalResourceKind.DIRECTORY,
            ),
        ),
    )

    assert resolution.status is IntentResolutionStatus.RESOLVED
    assert resolution.candidates[0].reference == "/Users/example/ALL-is-One_Project"
    assert "/Users/example" not in str(resolution.describe())


def test_multiple_verified_targets_require_selection_and_vscode_filters_files() -> None:
    resolution = IntentResolutionService().resolve(
        _intent(LocalIntentKind.OPEN_IN_VSCODE, "ALL-is-One"),
        resource_candidates=(
            LocalResourceCandidate("ALL-is-One.txt", "/tmp/ALL-is-One.txt", "ALL-is-One.txt", LocalResourceKind.FILE),
            LocalResourceCandidate("ALL-is-One", "/tmp/ALL-is-One", "ALL-is-One", LocalResourceKind.DIRECTORY),
            LocalResourceCandidate("ALL-is-One", "/Documents/ALL-is-One", "Documents/ALL-is-One", LocalResourceKind.DIRECTORY),
        ),
    )

    assert resolution.status is IntentResolutionStatus.AMBIGUOUS
    assert [candidate.resource_kind for candidate in resolution.candidates] == [LocalResourceKind.DIRECTORY] * 2


def test_application_resolution_requires_discovered_application_facts() -> None:
    service = IntentResolutionService()
    intent = _intent(LocalIntentKind.OPEN_APPLICATION, "Calendar")

    assert service.resolve(intent).status is IntentResolutionStatus.NOT_FOUND
    resolution = service.resolve(intent, application_candidates=({"name": "Calendar", "path": "/Applications/Calendar.app"},))
    assert resolution.status is IntentResolutionStatus.RESOLVED
    assert resolution.describe()["candidates"] == (
        {"kind": "verified_application", "display_name": "Calendar", "resource_kind": None},
    )


def test_unknown_intent_is_not_actionable() -> None:
    resolution = IntentResolutionService().resolve(_intent(LocalIntentKind.UNKNOWN, None))

    assert resolution.status is IntentResolutionStatus.NOT_ACTIONABLE
    assert resolution.candidates == ()
