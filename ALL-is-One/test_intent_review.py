from Core.canonical_intent import CanonicalIntentService
from Core.intent_operation_bridge import IntentOperationBridge
from Core.intent_policy import IntentPolicyGate
from Core.intent_resolution import IntentResolutionService
from Core.intent_review import IntentReviewService, IntentReviewStatus
from Core.intent_translation import LocalIntentKind, TranslatedLocalIntent
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


def test_review_is_ready_without_leaking_the_resolved_path() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(TranslatedLocalIntent(LocalIntentKind.REVEAL_IN_FINDER, "Project"))
    resolution = IntentResolutionService().resolve(intent, resource_candidates=(LocalResourceCandidate("Project", "/private/Project", "Project", LocalResourceKind.DIRECTORY),))
    assessment = IntentPolicyGate().assess(resolution)
    draft = IntentOperationBridge().build(resolution, assessment, platform_system="Darwin")
    review = IntentReviewService().build(resolution, assessment, draft)

    assert review.status is IntentReviewStatus.READY_FOR_PROPOSAL
    assert review.action_id == "macos.finder.reveal"
    assert "/private/Project" not in str(review)


def test_ambiguous_review_requires_a_selection_not_an_operation() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(TranslatedLocalIntent(LocalIntentKind.REVEAL_IN_FINDER, "Project"))
    resolution = IntentResolutionService().resolve(intent, resource_candidates=(
        LocalResourceCandidate("Project", "/a/Project", "a/Project", LocalResourceKind.DIRECTORY),
        LocalResourceCandidate("Project", "/b/Project", "b/Project", LocalResourceKind.DIRECTORY),
    ))
    assessment = IntentPolicyGate().assess(resolution)
    draft = IntentOperationBridge().build(resolution, assessment, platform_system="Darwin")
    review = IntentReviewService().build(resolution, assessment, draft)

    assert review.status is IntentReviewStatus.SELECTION_REQUIRED
    assert review.action_id is None
