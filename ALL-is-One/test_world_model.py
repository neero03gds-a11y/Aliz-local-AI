from datetime import datetime, timezone

import pytest

from Core.world_model import (
    WorldEntity,
    WorldModelService,
    WorldRelation,
    WorldTruthStatus,
)


NOW = datetime(2026, 8, 20, 11, 0, tzinfo=timezone.utc)


def entity(identifier: str, status=WorldTruthStatus.SOURCED) -> WorldEntity:
    evidence = () if status is WorldTruthStatus.UNKNOWN else (f"e-{identifier}",)
    return WorldEntity(identifier, "application", {"available": True} if evidence else {}, status, evidence, 0.9)


def test_world_model_keeps_truth_status_and_relations_explicit() -> None:
    snapshot = WorldModelService().build(
        entities=(entity("finder"), entity("folder")),
        relations=(WorldRelation("r1", "finder", "can_reveal", "folder", WorldTruthStatus.DERIVED, ("e-r1",), 0.7),),
        created_at=NOW,
    )
    assert snapshot.diagnostic()["truth_status_counts"]["derived"] == 1
    assert snapshot.diagnostic()["execution_enabled"] is False
    assert snapshot.diagnostic()["payload_included"] is False


def test_world_model_unknown_is_first_class_and_evidence_free() -> None:
    snapshot = WorldModelService().build(entities=(entity("unknown", WorldTruthStatus.UNKNOWN),), relations=(), created_at=NOW)
    assert snapshot.entities[0].truth_status is WorldTruthStatus.UNKNOWN
    with pytest.raises(ValueError, match="cannot claim"):
        WorldEntity("x", "state", {}, WorldTruthStatus.UNKNOWN, ("e",), 0.1)


def test_world_model_rejects_unknown_entity_relations_and_nested_payload() -> None:
    with pytest.raises(ValueError, match="known entities"):
        WorldModelService().build(
            entities=(entity("one"),),
            relations=(WorldRelation("r", "one", "rel", "missing", WorldTruthStatus.SOURCED, ("e",), 1.0),),
            created_at=NOW,
        )
    with pytest.raises(ValueError, match="must be scalar"):
        WorldEntity("x", "state", {"nested": []}, WorldTruthStatus.SOURCED, ("e",), 1.0)


def test_world_model_requires_evidence_for_non_unknown_states() -> None:
    with pytest.raises(ValueError, match="require evidence"):
        WorldEntity("x", "state", {}, WorldTruthStatus.CONFLICTED, (), 0.5)
