from __future__ import annotations

import pytest

from Core.core import Core

from Core.canonical_intent import (
    CanonicalIntent,
    CanonicalIntentKind,
    CanonicalIntentService,
    IntentClaimOrigin,
)
from Core.intent_policy import IntentPolicyStatus
from Core.intent_translation import LocalIntentKind, TranslatedLocalIntent
from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Platform.adapter import PlatformAdapter
from Platform.event_bus import EventBus
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind
from pathlib import Path
from tempfile import TemporaryDirectory


class _Platform(PlatformAdapter):
    def __init__(self) -> None:
        self.events = EventBus()

    def discover(self):
        return {}

    def start_monitor(self) -> None:
        pass

    def stop_monitor(self) -> None:
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self) -> bool:
        return True

    def search_local_resources(self, name_query: str, *, maximum_results: int = 20, kind=None):
        if name_query == "ALL-is-One_Project" and kind in {None, LocalResourceKind.DIRECTORY}:
            return (
                LocalResourceCandidate(
                    "ALL-is-One_Project",
                    "/Users/example/ALL-is-One_Project",
                    "ALL-is-One_Project",
                    LocalResourceKind.DIRECTORY,
                ),
            )
        return ()


def test_provider_claim_becomes_a_bounded_canonical_intent() -> None:
    intent = CanonicalIntentService().from_provider_claim(
        TranslatedLocalIntent(LocalIntentKind.OPEN_IN_VSCODE, "ALL-is-One_Project"),
        provider_id="openai",
        model_id="gpt-5.6-sol",
    )

    assert intent.kind is CanonicalIntentKind.OPEN_LOCAL_RESOURCE_IN_VSCODE
    assert intent.target_label == "ALL-is-One_Project"
    assert intent.origin is IntentClaimOrigin.PROVIDER_TRANSLATION
    assert intent.provider_id == "openai"
    assert intent.model_id == "gpt-5.6-sol"
    assert "approved_action" not in intent.describe()
    assert "capability" not in intent.describe()


def test_unknown_claim_stays_targetless_and_has_no_hidden_authority() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(
        TranslatedLocalIntent(LocalIntentKind.UNKNOWN)
    )

    assert intent.kind is CanonicalIntentKind.UNKNOWN
    assert intent.target_label is None
    assert intent.origin is IntentClaimOrigin.DETERMINISTIC_INTERACTION


def test_canonical_intent_rejects_path_like_targets_and_missing_provider_provenance() -> None:
    with pytest.raises(ValueError, match="non-path"):
        CanonicalIntent(
            CanonicalIntentKind.REVEAL_LOCAL_RESOURCE,
            "/Users/example",
            IntentClaimOrigin.DETERMINISTIC_INTERACTION,
        )
    with pytest.raises(ValueError, match="provider and model"):
        CanonicalIntent(
            CanonicalIntentKind.OPEN_VERIFIED_APPLICATION,
            "Calendar",
            IntentClaimOrigin.PROVIDER_TRANSLATION,
            provider_id="openai",
        )


def test_voice_origin_is_structural_and_does_not_store_a_transcript() -> None:
    intent = CanonicalIntentService().from_deterministic_local_claim(
        TranslatedLocalIntent(LocalIntentKind.OPEN_APPLICATION, "Calendar"),
        origin=IntentClaimOrigin.VOICE_TRANSCRIPT,
    )

    assert intent.origin is IntentClaimOrigin.VOICE_TRANSCRIPT
    assert set(intent.describe()) == {
        "intent_id", "kind", "target_label", "origin", "provider_id", "model_id", "created_at"
    }


def test_ready_core_owns_provider_claim_canonicalization() -> None:
    with TemporaryDirectory() as directory:
        constitution = Path(directory) / "constitution.md"
        constitution.write_text("# Test Constitution\\n\\n**Verzió:** 1.0\\n", encoding="utf-8")
        core = Core(constitution_path=constitution)
        core.start(
            EngineRuntime(
                config=EngineConfig(log_level="INFO", log_file=None),
                platform=_Platform(),
                discovery_snapshot={},
            )
        )
        intent = core.canonicalize_provider_intent(
            TranslatedLocalIntent(LocalIntentKind.REVEAL_IN_FINDER, "ALL-is-One_Project"),
            provider_id="openai",
            model_id="gpt-5.6-sol",
        )
        assert intent.kind is CanonicalIntentKind.REVEAL_LOCAL_RESOURCE
        assert intent.target_label == "ALL-is-One_Project"
        core.stop()


def test_ready_core_resolves_only_current_platform_facts() -> None:
    with TemporaryDirectory() as directory:
        constitution = Path(directory) / "constitution.md"
        constitution.write_text("# Test Constitution\\n\\n**Verzió:** 1.0\\n", encoding="utf-8")
        core = Core(constitution_path=constitution)
        core.start(
            EngineRuntime(
                config=EngineConfig(log_level="INFO", log_file=None),
                platform=_Platform(),
                discovery_snapshot={},
            )
        )
        resolution = core.resolve_canonical_intent(
            CanonicalIntentService().from_deterministic_local_claim(
                TranslatedLocalIntent(LocalIntentKind.OPEN_IN_VSCODE, "ALL-is-One_Project")
            )
        )
        assert resolution.status.value == "resolved"
        assert resolution.candidates[0].display_name == "ALL-is-One_Project"
        assessment = core.assess_resolved_intent(resolution)
        assert assessment.status is IntentPolicyStatus.ELIGIBLE_FOR_CONTRACT
        core.stop()


def test_ready_core_prepares_one_complete_non_executing_intent_chain() -> None:
    with TemporaryDirectory() as directory:
        constitution = Path(directory) / "constitution.md"
        constitution.write_text("# Test Constitution\\n\\n**Verzió:** 1.0\\n", encoding="utf-8")
        core = Core(constitution_path=constitution)
        core.start(EngineRuntime(config=EngineConfig(log_level="INFO", log_file=None), platform=_Platform(), discovery_snapshot={"platform": {"system": "Darwin"}}))
        intent = CanonicalIntentService().from_deterministic_local_claim(
            TranslatedLocalIntent(LocalIntentKind.OPEN_IN_VSCODE, "ALL-is-One_Project")
        )
        preparation = core.prepare_intent_decision(intent)

        assert preparation.review.status.value == "not_ready"
        assert preparation.operation_draft.request is None
        assert core.decision_log == ()
        core.stop()


def test_ready_core_can_explicitly_propose_a_ready_preparation_without_execution() -> None:
    with TemporaryDirectory() as directory:
        constitution = Path(directory) / "constitution.md"
        constitution.write_text("# Test Constitution\\n\\n**Verzió:** 1.0\\n", encoding="utf-8")
        core = Core(constitution_path=constitution)
        core.start(EngineRuntime(config=EngineConfig(log_level="INFO", log_file=None), platform=_Platform(), discovery_snapshot={"platform": {"system": "Darwin"}}))
        intent = CanonicalIntentService().from_deterministic_local_claim(TranslatedLocalIntent(LocalIntentKind.REVEAL_IN_FINDER, "ALL-is-One_Project"))
        decision = core.propose_prepared_intent(core.prepare_intent_decision(intent))
        assert decision.request_id
        assert len(core.decision_log) == 1
        core.stop()
