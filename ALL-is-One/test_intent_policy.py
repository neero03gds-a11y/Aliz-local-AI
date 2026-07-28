from __future__ import annotations

from Core.canonical_intent import CanonicalIntentService
from Core.decision import PolicyLevel
from Core.intent_policy import IntentPolicyGate, IntentPolicyStatus
from Core.intent_resolution import IntentResolutionService
from Core.intent_translation import LocalIntentKind, TranslatedLocalIntent
from Core.operation_contract import OperationKind
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


def test_only_a_single_resolved_open_or_reveal_intent_is_eligible_for_contract() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(
        TranslatedLocalIntent(LocalIntentKind.REVEAL_IN_FINDER, "Project")
    )
    resolution = IntentResolutionService().resolve(
        intent,
        resource_candidates=(LocalResourceCandidate("Project", "/tmp/Project", "Project", LocalResourceKind.DIRECTORY),),
    )
    assessment = IntentPolicyGate().assess(resolution)

    assert assessment.status is IntentPolicyStatus.ELIGIBLE_FOR_CONTRACT
    assert assessment.operation_kind is OperationKind.REVEAL
    assert assessment.policy_level is PolicyLevel.LOW


def test_ambiguous_or_unknown_intents_cannot_enter_the_contract_bridge() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(TranslatedLocalIntent(LocalIntentKind.UNKNOWN))
    resolution = IntentResolutionService().resolve(intent)

    assessment = IntentPolicyGate().assess(resolution)
    assert assessment.status is IntentPolicyStatus.NOT_RESOLVED
    assert assessment.operation_kind is None
