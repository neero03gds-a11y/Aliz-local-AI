"""Truthful framework status for future UI composition; no chat or knowledge text."""
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping


@dataclass(frozen=True, slots=True)
class AlizStatusView:
    lifecycle: str
    identity_bound: bool
    constitution_verified: bool
    knowledge_candidate_count: int
    memory_entry_count: int
    neural_enabled: bool = False
    external_execution_enabled: bool = False

    @classmethod
    def from_snapshot(cls, snapshot) -> "AlizStatusView":
        knowledge = snapshot.knowledge.get("framework", {}).get("registry", {})
        memory = snapshot.memory.get("framework", {})
        return cls(snapshot.state.value,
            bool(snapshot.identity.get("binding_current", False)),
            not bool(snapshot.governance.get("restricted", True)),
            int(knowledge.get("candidate_count", 0)), int(memory.get("entry_count", 0)),
            bool(snapshot.neural.get("inference_enabled", False)),
            bool(snapshot.external_runtime.get("execution_enabled", False)))

    def diagnostic(self) -> Mapping[str, object]:
        return MappingProxyType({
            "lifecycle": self.lifecycle, "identity_bound": self.identity_bound,
            "constitution_verified": self.constitution_verified,
            "knowledge_candidate_count": self.knowledge_candidate_count,
            "memory_entry_count": self.memory_entry_count,
            "neural_enabled": self.neural_enabled,
            "external_execution_enabled": self.external_execution_enabled,
            "general_knowledge_verified": False, "semantic_competency_verified": False,
        })
