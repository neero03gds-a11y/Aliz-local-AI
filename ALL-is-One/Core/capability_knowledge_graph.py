"""Verified, read-only capability graph for Presentation consumers.

The graph contains metadata and relationships only.  It never exposes
credentials, record payloads, user messages, platform handles or execution
authority.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from hashlib import sha256
import json
from types import MappingProxyType
from typing import Mapping, Sequence

from Core.capability_registry import Capability
from Core.integration_catalog import IntegrationDescriptor
from Core.operation_contract import OperationContract, OperationKind
from Core.self_model import SelfModelSnapshot, SelfModelStatus
from Core.skill_runtime import SkillDescriptor


SCHEMA = "capability_knowledge_graph_snapshot.v1"
_FORBIDDEN_TERMS = frozenset(
    {
        "credential", "password", "secret", "token", "api_key", "message",
        "transcript", "voice_sample", "memory_payload", "provider_payload",
        "path", "command",
    }
)


class GraphOrigin(StrEnum):
    LIVE = "live"
    PREVIEW = "preview"
    PLANNED = "planned"


class GraphNodeType(StrEnum):
    SYSTEM = "system"
    CAPABILITY = "capability"
    SKILL = "skill"
    AGENT = "agent"
    INTEGRATION = "integration"
    PROVIDER = "provider"
    PLATFORM = "platform"
    POLICY = "policy"
    EVIDENCE = "evidence"
    KNOWLEDGE = "knowledge"
    MEMORY = "memory"
    MISSING = "missing"


class GraphNodeStatus(StrEnum):
    DISCOVERED = "discovered"
    INSTALLED = "installed"
    VERIFIED = "verified"
    AVAILABLE = "available"
    ACTIVE = "active"
    DEGRADED = "degraded"
    BLOCKED = "blocked"
    REVOKED = "revoked"
    MISSING = "missing"
    PLANNED = "planned"


class GraphEdgeType(StrEnum):
    PROVIDES = "provides"
    REQUIRES = "requires"
    GOVERNED_BY = "governed_by"
    VERIFIED_BY = "verified_by"
    USES = "uses"
    COMPATIBLE_WITH = "compatible_with"
    RELATED_TO = "related_to"
    PROPOSED_FROM = "proposed_from"
    SUPERSEDES = "supersedes"
    BLOCKED_BY = "blocked_by"


@dataclass(frozen=True, slots=True)
class CapabilityGraphNode:
    node_id: str
    label: str
    node_type: GraphNodeType
    status: GraphNodeStatus
    source: str
    confidence: float
    platform: str | None = None
    capability_level: int | None = None
    risk: str | None = None
    version: str | None = None
    reversible: bool | None = None

    def __post_init__(self) -> None:
        if not self.node_id.strip() or not self.label.strip() or not self.source.strip():
            raise ValueError("Graph nodes require a stable id, label and source.")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Graph node confidence must be between zero and one.")
        if self.capability_level is not None and self.capability_level not in range(7):
            raise ValueError("Capability Level must be between L0 and L6.")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "node_id": self.node_id,
                "label": self.label,
                "node_type": self.node_type.value,
                "status": self.status.value,
                "source": self.source,
                "confidence": self.confidence,
                "platform": self.platform,
                "capability_level": self.capability_level,
                "risk": self.risk,
                "version": self.version,
                "reversible": self.reversible,
            }
        )


@dataclass(frozen=True, slots=True)
class CapabilityGraphEdge:
    source_id: str
    target_id: str
    edge_type: GraphEdgeType
    source: str
    verified: bool = True

    def __post_init__(self) -> None:
        if not self.source_id.strip() or not self.target_id.strip() or not self.source.strip():
            raise ValueError("Graph edges require endpoints and a source.")
        if self.source_id == self.target_id:
            raise ValueError("Graph edges cannot point to the same node.")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "source_id": self.source_id,
                "target_id": self.target_id,
                "edge_type": self.edge_type.value,
                "source": self.source,
                "verified": self.verified,
            }
        )


@dataclass(frozen=True, slots=True)
class CapabilityKnowledgeGraphSnapshot:
    snapshot_id: str
    generated_at: datetime
    owner_scope: str
    source_revision: str
    integrity_state: str
    origin: GraphOrigin
    nodes: tuple[CapabilityGraphNode, ...]
    edges: tuple[CapabilityGraphEdge, ...]
    schema_version: str = SCHEMA

    def __post_init__(self) -> None:
        if self.schema_version != SCHEMA:
            raise ValueError("Unsupported capability graph schema.")
        if self.generated_at.tzinfo is None:
            raise ValueError("Capability graph timestamps must be timezone-aware.")
        if not all(value.strip() for value in (self.snapshot_id, self.owner_scope, self.source_revision, self.integrity_state)):
            raise ValueError("Capability graph metadata cannot be blank.")
        node_ids = tuple(node.node_id for node in self.nodes)
        if len(node_ids) != len(set(node_ids)):
            raise ValueError("Capability graph node ids must be unique.")
        known = set(node_ids)
        edge_keys: set[tuple[str, str, GraphEdgeType]] = set()
        for edge in self.edges:
            if edge.source_id not in known or edge.target_id not in known:
                raise ValueError("Capability graph edges must reference known nodes.")
            key = (edge.source_id, edge.target_id, edge.edge_type)
            if key in edge_keys:
                raise ValueError("Capability graph edges must be unique.")
            edge_keys.add(key)

    def describe(self) -> Mapping[str, object]:
        result: dict[str, object] = {
            "schema_version": self.schema_version,
            "snapshot_id": self.snapshot_id,
            "generated_at": self.generated_at.isoformat(),
            "owner_scope": self.owner_scope,
            "source_revision": self.source_revision,
            "integrity_state": self.integrity_state,
            "origin": self.origin.value,
            "nodes": tuple(node.describe() for node in self.nodes),
            "edges": tuple(edge.describe() for edge in self.edges),
        }
        _reject_sensitive_metadata(result)
        return MappingProxyType(result)


class CapabilityKnowledgeGraphService:
    """Compose a deterministic graph from explicit Core-owned catalogs."""

    def build(
        self,
        *,
        self_model: SelfModelSnapshot,
        capabilities: Mapping[str, Capability],
        skills: Sequence[SkillDescriptor],
        integrations: Sequence[IntegrationDescriptor],
        contracts: Sequence[OperationContract],
        owner_scope: str,
        source_revision: str,
    ) -> CapabilityKnowledgeGraphSnapshot:
        nodes: dict[str, CapabilityGraphNode] = {}
        edges: dict[tuple[str, str, GraphEdgeType], CapabilityGraphEdge] = {}

        self._add(nodes, CapabilityGraphNode("system.all-is-one", "ALL-is-One", GraphNodeType.SYSTEM, GraphNodeStatus.ACTIVE, "self_model", 1.0))
        for level in ("low", "medium", "high"):
            self._add(nodes, CapabilityGraphNode(f"policy.{level}", f"{level.title()} risk Policy", GraphNodeType.POLICY, GraphNodeStatus.VERIFIED, "operation_policy", 1.0, risk=level))

        for name, capability in sorted(capabilities.items()):
            node_id = f"capability.{name}"
            status = GraphNodeStatus.AVAILABLE if capability.available else GraphNodeStatus.MISSING
            self._add(nodes, CapabilityGraphNode(node_id, name, GraphNodeType.CAPABILITY, status, "capability_registry", 1.0, capability_level=1 if capability.available else 0))
            self._edge(edges, "system.all-is-one", node_id, GraphEdgeType.PROVIDES, "capability_registry")

        for skill in sorted(skills, key=lambda item: item.id):
            missing = tuple(cap for cap in skill.required_capabilities if not capabilities.get(cap, Capability(cap, False, {})).available)
            node_id = f"skill.{skill.id}"
            self._add(nodes, CapabilityGraphNode(node_id, skill.name, GraphNodeType.SKILL, GraphNodeStatus.BLOCKED if missing else GraphNodeStatus.VERIFIED, "skill_runtime", 1.0, capability_level=2 if skill.read_only and not missing else 1, reversible=True))
            self._edge(edges, "system.all-is-one", node_id, GraphEdgeType.PROVIDES, "skill_runtime")
            for required in sorted(skill.required_capabilities):
                capability_id = f"capability.{required}"
                if capability_id in nodes:
                    self._edge(edges, node_id, capability_id, GraphEdgeType.REQUIRES, "skill_runtime")

        contract_by_operation = {contract.action: contract for contract in contracts}
        for integration in sorted(integrations, key=lambda item: item.integration_id):
            related = tuple(contract_by_operation[operation] for operation in integration.operation_ids if operation in contract_by_operation)
            missing_contract = len(related) != len(integration.operation_ids)
            required_caps = tuple(sorted({contract.capability for contract in related}))
            unavailable = any(not capabilities.get(name, Capability(name, False, {})).available for name in required_caps)
            status = GraphNodeStatus.BLOCKED if missing_contract or unavailable else GraphNodeStatus.VERIFIED
            node_id = f"integration.{integration.integration_id}"
            self._add(nodes, CapabilityGraphNode(node_id, integration.label, GraphNodeType.INTEGRATION, status, "integration_catalog", 1.0, platform=integration.platform, capability_level=3 if status is GraphNodeStatus.VERIFIED else 1, reversible=True))
            self._edge(edges, "system.all-is-one", node_id, GraphEdgeType.PROVIDES, "integration_catalog")
            for capability in required_caps:
                capability_id = f"capability.{capability}"
                if capability_id in nodes:
                    self._edge(edges, node_id, capability_id, GraphEdgeType.REQUIRES, "operation_contract_catalog")
            for level in sorted({_policy_level(contract.kind) for contract in related}):
                self._edge(edges, node_id, f"policy.{level}", GraphEdgeType.GOVERNED_BY, "operation_policy")

        ai_component = next((entry for entry in self_model.components if entry.name == "ai_provider"), None)
        if ai_component is not None:
            provider_status = _self_status(ai_component.status)
            self._add(nodes, CapabilityGraphNode("provider.configured-ai", "Configured AI provider", GraphNodeType.PROVIDER, provider_status, ai_component.source, 1.0, reversible=True))
            self._edge(edges, "system.all-is-one", "provider.configured-ai", GraphEdgeType.USES, ai_component.source)

        sorted_nodes = tuple(sorted(nodes.values(), key=lambda item: item.node_id))
        sorted_edges = tuple(sorted(edges.values(), key=lambda item: (item.source_id, item.target_id, item.edge_type.value)))
        integrity_state = str(self_model.integrity.details.get("status", self_model.integrity.status.value))
        digest_payload = {
            "owner_scope": owner_scope,
            "source_revision": source_revision,
            "integrity_state": integrity_state,
            "nodes": [dict(node.describe()) for node in sorted_nodes],
            "edges": [dict(edge.describe()) for edge in sorted_edges],
        }
        snapshot_id = sha256(json.dumps(digest_payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        return CapabilityKnowledgeGraphSnapshot(snapshot_id, self_model.created_at, owner_scope, source_revision, integrity_state, GraphOrigin.LIVE, sorted_nodes, sorted_edges)

    @staticmethod
    def _add(nodes: dict[str, CapabilityGraphNode], node: CapabilityGraphNode) -> None:
        if node.node_id in nodes:
            raise ValueError(f"Duplicate capability graph node: {node.node_id}")
        nodes[node.node_id] = node

    @staticmethod
    def _edge(edges: dict[tuple[str, str, GraphEdgeType], CapabilityGraphEdge], source_id: str, target_id: str, edge_type: GraphEdgeType, source: str) -> None:
        key = (source_id, target_id, edge_type)
        edges[key] = CapabilityGraphEdge(source_id, target_id, edge_type, source)


def _policy_level(kind: OperationKind) -> str:
    if kind in {OperationKind.REVEAL, OperationKind.OPEN, OperationKind.SPEAK, OperationKind.WINDOW}:
        return "low"
    if kind in {OperationKind.CREATE, OperationKind.MODIFY, OperationKind.TRASH, OperationKind.RESTORE}:
        return "medium"
    return "high"


def _self_status(status: SelfModelStatus) -> GraphNodeStatus:
    return {
        SelfModelStatus.OBSERVED: GraphNodeStatus.AVAILABLE,
        SelfModelStatus.DECLARED: GraphNodeStatus.INSTALLED,
        SelfModelStatus.NOT_CONFIGURED: GraphNodeStatus.MISSING,
        SelfModelStatus.UNAVAILABLE: GraphNodeStatus.DEGRADED,
        SelfModelStatus.UNKNOWN: GraphNodeStatus.DISCOVERED,
        SelfModelStatus.NOT_IMPLEMENTED: GraphNodeStatus.MISSING,
    }[status]


def _reject_sensitive_metadata(value: object, *, location: str = "root") -> None:
    if isinstance(value, Mapping):
        for key, item in value.items():
            normalized = str(key).casefold()
            if any(term in normalized for term in _FORBIDDEN_TERMS):
                raise ValueError(f"Sensitive graph metadata is forbidden at {location}.{key}.")
            _reject_sensitive_metadata(item, location=f"{location}.{key}")
    elif isinstance(value, (tuple, list)):
        for index, item in enumerate(value):
            _reject_sensitive_metadata(item, location=f"{location}[{index}]")
