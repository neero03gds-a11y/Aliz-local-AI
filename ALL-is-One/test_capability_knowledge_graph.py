from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.capability_knowledge_graph import (
    CapabilityGraphEdge,
    CapabilityGraphNode,
    CapabilityKnowledgeGraphService,
    CapabilityKnowledgeGraphSnapshot,
    GraphEdgeType,
    GraphNodeStatus,
    GraphNodeType,
    GraphOrigin,
)
from Core.capability_registry import Capability
from Core.integration_catalog import IntegrationDescriptor
from Core.operation_contract import OperationContractCatalog
from Core.self_model import SelfModelEntry, SelfModelSnapshot, SelfModelStatus
from Core.skill_runtime import SkillDescriptor
from Core.core import Core
from test_core import FakePlatform, _constitution, _engine_runtime


NOW = datetime(2026, 8, 3, 12, 0, tzinfo=timezone.utc)


def _self_model() -> SelfModelSnapshot:
    entry = lambda name, status=SelfModelStatus.OBSERVED, source="test": SelfModelEntry(name, status, source, NOW)
    return SelfModelSnapshot(
        NOW,
        entry("identity"),
        entry("configuration"),
        entry("capabilities"),
        entry("runtime_state"),
        SelfModelEntry("integrity", SelfModelStatus.OBSERVED, "integrity_service", NOW, {"status": "verified"}),
        (
            entry("core", source="core_runtime"),
            entry("ai_provider", SelfModelStatus.NOT_CONFIGURED, "ai_provider_service"),
        ),
    )


def _build():
    return CapabilityKnowledgeGraphService().build(
        self_model=_self_model(),
        capabilities={
            "filesystem": Capability("filesystem", True, {"home_path": "/Users/private"}),
            "applications": Capability("applications", False, {"api_key": "must-not-leak"}),
        },
        skills=(SkillDescriptor("workspace", "Workspace", "Read workspace", ("filesystem",)),),
        integrations=(
            IntegrationDescriptor("macos.visual_use", "macOS", "Finder", ("macos.finder.reveal",)),
        ),
        contracts=OperationContractCatalog.default_contracts(),
        owner_scope="local_owner",
        source_revision="constitution:1.0",
    )


def test_graph_is_deterministic_and_contains_verified_dependencies() -> None:
    first = _build()
    second = _build()
    assert first.snapshot_id == second.snapshot_id
    assert first.describe() == second.describe()
    nodes = {node.node_id: node for node in first.nodes}
    assert nodes["capability.filesystem"].status is GraphNodeStatus.AVAILABLE
    assert nodes["capability.applications"].status is GraphNodeStatus.MISSING
    assert nodes["skill.workspace"].status is GraphNodeStatus.VERIFIED
    assert nodes["integration.macos.visual_use"].status is GraphNodeStatus.VERIFIED
    edge_keys = {(edge.source_id, edge.target_id, edge.edge_type) for edge in first.edges}
    assert ("skill.workspace", "capability.filesystem", GraphEdgeType.REQUIRES) in edge_keys
    assert ("integration.macos.visual_use", "policy.low", GraphEdgeType.GOVERNED_BY) in edge_keys


def test_graph_description_is_payloadless_and_does_not_copy_capability_details() -> None:
    rendered = repr(dict(_build().describe()))
    assert "/Users/private" not in rendered
    assert "must-not-leak" not in rendered
    assert "api_key" not in rendered
    assert "home_path" not in rendered


def test_graph_rejects_unknown_edge_endpoints() -> None:
    node = CapabilityGraphNode("system.all-is-one", "ALL-is-One", GraphNodeType.SYSTEM, GraphNodeStatus.ACTIVE, "test", 1.0)
    edge = CapabilityGraphEdge("system.all-is-one", "missing.node", GraphEdgeType.REQUIRES, "test")
    try:
        CapabilityKnowledgeGraphSnapshot("snapshot", NOW, "local_owner", "test:1", "verified", GraphOrigin.LIVE, (node,), (edge,))
    except ValueError as error:
        assert "known nodes" in str(error)
    else:
        raise AssertionError("Unknown graph edge endpoints must be rejected.")


def test_core_exposes_only_the_read_only_graph_description_while_ready() -> None:
    with TemporaryDirectory() as directory:
        core = Core(constitution_path=_constitution(Path(directory) / "constitution.md"))
        core.start(_engine_runtime(FakePlatform()))
        graph = core.describe_capability_knowledge_graph()
        assert graph["schema_version"] == "capability_knowledge_graph_snapshot.v1"
        assert graph["origin"] == "live"
        assert any(node["node_id"] == "capability.filesystem" for node in graph["nodes"])
        core.stop()
        try:
            core.describe_capability_knowledge_graph()
        except RuntimeError as error:
            assert "READY" in str(error)
        else:
            raise AssertionError("Stopped Core must not publish a live capability graph.")
