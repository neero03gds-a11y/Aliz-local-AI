from Core.canonical_intent import CanonicalIntentService
from Core.intent_operation_bridge import IntentOperationBridge, IntentOperationBridgeStatus
from Core.intent_policy import IntentPolicyGate
from Core.intent_resolution import IntentResolutionService
from Core.intent_translation import LocalIntentKind, TranslatedLocalIntent
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind


def test_bridge_creates_only_a_valid_macos_reveal_request() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(TranslatedLocalIntent(LocalIntentKind.REVEAL_IN_FINDER, "Project"))
    resolution = IntentResolutionService().resolve(intent, resource_candidates=(LocalResourceCandidate("Project", "/tmp/Project", "Project", LocalResourceKind.DIRECTORY),))
    draft = IntentOperationBridge().build(resolution, IntentPolicyGate().assess(resolution), platform_system="Darwin")

    assert draft.status is IntentOperationBridgeStatus.READY_FOR_PROPOSAL
    assert draft.request is not None
    assert draft.request.action == "macos.finder.reveal"
    assert dict(draft.request.parameters) == {"target_path": "/tmp/Project"}


def test_vscode_requires_a_verified_supporting_application_target_on_macos() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(TranslatedLocalIntent(LocalIntentKind.OPEN_IN_VSCODE, "Project"))
    resolution = IntentResolutionService().resolve(intent, resource_candidates=(LocalResourceCandidate("Project", "/tmp/Project", "Project", LocalResourceKind.DIRECTORY),))
    assessment = IntentPolicyGate().assess(resolution)

    missing = IntentOperationBridge().build(resolution, assessment, platform_system="Darwin")
    assert missing.status is IntentOperationBridgeStatus.SUPPORTING_TARGET_MISSING
    ready = IntentOperationBridge().build(resolution, assessment, platform_system="Darwin", vscode_application_path="/Applications/Visual Studio Code.app")
    assert ready.status is IntentOperationBridgeStatus.READY_FOR_PROPOSAL
    assert ready.request is not None and ready.request.action == "macos.document.open"
