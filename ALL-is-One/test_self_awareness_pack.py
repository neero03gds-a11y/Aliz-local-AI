from pathlib import Path

from Core.capability_gap import CapabilityGapKind
from Core.core import Core
from Core.potential_capability import (
    CapabilityRequirement,
    CapabilityRequirementKind,
    PotentialCapabilityDefinition,
    PotentialCapabilityStatus,
    macos_full_use_definition,
)
from Core.response_composition import ResponseLanguage
from Core.self_query import SelfQuery, SelfQueryKind
from Engine.config import EngineConfig
from Engine.runtime import EngineRuntime
from Platform.adapter import PlatformAdapter
from Platform.event_bus import EventBus


class FakePlatform(PlatformAdapter):
    def __init__(self):
        self.events = EventBus()

    def discover(self):
        return {}

    def start_monitor(self):
        pass

    def stop_monitor(self):
        pass

    def subscribe_events(self, handler):
        return self.events.subscribe(handler)

    def is_supported(self):
        return True


def ready_core(tmp_path: Path) -> Core:
    constitution = tmp_path / "constitution.md"
    constitution.write_text("# Test\n\n**Verzió:** 1.0\n", encoding="utf-8")
    discovery = {
        "platform": {"system": "Darwin"},
        "filesystem": {"home_exists": True},
        "software": {"application_catalog": ({"name": "Calendar"},)},
        "voice": {
            "speech_output": {"available": True},
            "speech_input": {"available": False},
        },
    }
    core = Core(constitution_path=constitution)
    core.start(EngineRuntime(EngineConfig("INFO", None), FakePlatform(), discovery))
    return core


def test_self_model_becomes_sourced_cognition_without_persistence(tmp_path: Path) -> None:
    core = ready_core(tmp_path)
    statements = core.inspect_self_evidence()
    identity = core.query_self(SelfQuery(SelfQueryKind.IDENTITY))

    assert statements
    assert all(item.metadata["subject_id"] == "system.all-is-one" for item in statements)
    assert all(item.evidence[0].source_kind.value == "self_model" for item in statements)
    assert any("self.identity.configured" in item.payload for item in identity)


def test_capability_gap_awareness_distinguishes_observed_absence(tmp_path: Path) -> None:
    core = ready_core(tmp_path)
    gaps = core.inspect_capability_gaps()
    indexed = {item.identifier: item.kind for item in gaps}
    assert indexed["capability:speech_input"] is CapabilityGapKind.UNAVAILABLE
    assert indexed["component:ai_provider"] is CapabilityGapKind.NOT_CONFIGURED


def test_potential_capability_is_not_claimed_as_current(tmp_path: Path) -> None:
    core = ready_core(tmp_path)
    assessment = core.assess_potential_capability(macos_full_use_definition())
    missing_ids = {item.identifier for item in assessment.missing}

    assert assessment.status is PotentialCapabilityStatus.POTENTIAL
    assert "macos.files.create_file" not in missing_ids
    assert "macos.files.create_folder" not in missing_ids
    assert "macos.files.copy_file" not in missing_ids
    assert "macos.files.replace_text" not in missing_ids
    assert "macos.full_use.acceptance" in missing_ids
    assert any(item.identifier == "macOS" for item in assessment.satisfied)


def test_unverified_development_path_remains_vision(tmp_path: Path) -> None:
    core = ready_core(tmp_path)
    definition = PotentialCapabilityDefinition(
        "future.unknown",
        "Ismeretlen jövőbeli képesség",
        (CapabilityRequirement(CapabilityRequirementKind.COMPONENT, "future.component"),),
        implementation_path_verified=False,
    )
    assert core.assess_potential_capability(definition).status is PotentialCapabilityStatus.VISION


def test_self_explanation_is_local_and_language_aware(tmp_path: Path) -> None:
    core = ready_core(tmp_path)
    hu = core.explain_capability_state((macos_full_use_definition(),))
    en = core.explain_capability_state(
        (macos_full_use_definition(),), language=ResponseLanguage.ENGLISH
    )
    assert "Jelenleg" in hu.text
    assert "I currently have" in en.text
    assert hu.used_provider is False
