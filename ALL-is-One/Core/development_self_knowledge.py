"""Read-only, evidence-bound development self-knowledge snapshots."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from types import MappingProxyType
from typing import Mapping

from Core.acceptance_registry import AcceptanceRegistry
from Core.capability_maturity import (
    CapabilityEvidenceStatus,
    CapabilityMaturityRegistry,
    CapabilityReadiness,
)


@dataclass(frozen=True, slots=True)
class DevelopmentKnowledgeSource:
    source_id: str
    path: str
    authority: str
    purpose: str
    available: bool


@dataclass(frozen=True, slots=True)
class DevelopmentSelfKnowledgeSnapshot:
    schema: str
    snapshot_id: str
    created_at: datetime
    readiness: Mapping[str, tuple[str, ...]]
    evidence_status: Mapping[str, tuple[str, ...]]
    acceptance: Mapping[str, object]
    sources: tuple[DevelopmentKnowledgeSource, ...]
    automatic_governance_changes_allowed: bool

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": self.schema,
                "snapshot_id": self.snapshot_id,
                "created_at": self.created_at.isoformat(),
                "readiness": dict(self.readiness),
                "evidence_status": dict(self.evidence_status),
                "acceptance": dict(self.acceptance),
                "sources": tuple(
                    {
                        "source_id": source.source_id,
                        "path": source.path,
                        "authority": source.authority,
                        "purpose": source.purpose,
                        "available": source.available,
                    }
                    for source in self.sources
                ),
                "automatic_governance_changes_allowed": self.automatic_governance_changes_allowed,
            }
        )


class DevelopmentSelfKnowledgeService:
    """Build a bounded self-image without parsing or rewriting project documents."""

    SCHEMA = "all-is-one.development-self-knowledge-snapshot.v2"
    SOURCE_SCHEMA = "all-is-one.development-self-knowledge-sources.v1"
    POLICY_SCHEMA = "all-is-one.development-experience-reflection-policy.v1"

    def __init__(self, project_root: str | Path, knowledge_root: str | Path) -> None:
        self._project_root = Path(project_root).resolve()
        self._knowledge_root = Path(knowledge_root).resolve()
        self._registry = CapabilityMaturityRegistry.load(
            self._knowledge_root / "capability_maturity.json"
        )
        self._acceptance_registry = AcceptanceRegistry.load(
            self._knowledge_root / "Acceptance" / "acceptance_registry.json"
        )
        self._sources = self._load_sources()
        self._automatic_governance_changes_allowed = self._load_policy_guard()

    def inspect(self) -> DevelopmentSelfKnowledgeSnapshot:
        grouped: dict[str, list[str]] = {state.value: [] for state in CapabilityReadiness}
        evidence_grouped: dict[str, list[str]] = {
            state.value: [] for state in CapabilityEvidenceStatus
        }
        for capability_id, entry in self._registry.all().items():
            grouped[entry.readiness.value].append(capability_id)
            evidence_grouped[entry.evidence_status.value].append(capability_id)
        readiness = MappingProxyType(
            {state: tuple(sorted(capabilities)) for state, capabilities in grouped.items()}
        )
        evidence_status = MappingProxyType(
            {
                state: tuple(sorted(capabilities))
                for state, capabilities in evidence_grouped.items()
            }
        )
        acceptance_snapshot = self._acceptance_registry.snapshot()
        acceptance = MappingProxyType(
            {
                "schema": acceptance_snapshot.schema,
                "snapshot_id": acceptance_snapshot.snapshot_id,
                "record_count": len(acceptance_snapshot.records),
                "current_capability_count": len(acceptance_snapshot.current),
                "decision_counts": dict(acceptance_snapshot.decision_counts()),
            }
        )
        sources = tuple(
            DevelopmentKnowledgeSource(
                source_id=source["source_id"],
                path=source["path"],
                authority=source["authority"],
                purpose=source["purpose"],
                available=(self._project_root / source["path"]).exists(),
            )
            for source in self._sources
        )
        identity = json.dumps(
            {
                "readiness": dict(readiness),
                "evidence_status": dict(evidence_status),
                "acceptance": dict(acceptance),
                "sources": [
                    [item.source_id, item.path, item.authority, item.available] for item in sources
                ],
                "automatic_governance_changes_allowed": self._automatic_governance_changes_allowed,
            },
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        return DevelopmentSelfKnowledgeSnapshot(
            schema=self.SCHEMA,
            snapshot_id=hashlib.sha256(identity).hexdigest(),
            created_at=datetime.now(timezone.utc),
            readiness=readiness,
            evidence_status=evidence_status,
            acceptance=acceptance,
            sources=sources,
            automatic_governance_changes_allowed=self._automatic_governance_changes_allowed,
        )

    def _load_sources(self) -> tuple[dict[str, str], ...]:
        payload = json.loads((self._knowledge_root / "sources.json").read_text("utf-8"))
        if payload.get("schema") != self.SOURCE_SCHEMA:
            raise ValueError("Unsupported development self-knowledge source schema.")
        result: list[dict[str, str]] = []
        identifiers: set[str] = set()
        for item in payload.get("sources", ()):
            source = {
                key: str(item[key]).strip()
                for key in ("source_id", "path", "authority", "purpose")
            }
            path = Path(source["path"])
            if not all(source.values()) or path.is_absolute() or ".." in path.parts:
                raise ValueError("Development self-knowledge sources must be bounded project paths.")
            if source["source_id"] in identifiers:
                raise ValueError("Development self-knowledge source ids must be unique.")
            identifiers.add(source["source_id"])
            result.append(source)
        if not result:
            raise ValueError("Development self-knowledge requires explicit sources.")
        return tuple(result)

    def _load_policy_guard(self) -> bool:
        payload = json.loads(
            (self._knowledge_root / "experience_reflection_policy.json").read_text("utf-8")
        )
        if payload.get("schema") != self.POLICY_SCHEMA:
            raise ValueError("Unsupported development experience reflection policy.")
        actions = payload.get("automatic_actions")
        if not isinstance(actions, dict) or not actions:
            raise ValueError("Experience reflection policy requires automatic-action guards.")
        return any(bool(value) for value in actions.values())
