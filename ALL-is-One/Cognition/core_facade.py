"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from collections.abc import Mapping
from types import MappingProxyType
from Core.ai_interaction import AIInteractionRequest
from Core.cognition_evidence import CognitionStatement
from Core.cognition_service import CognitionServiceSnapshot
from Core.hybrid_cognition import HybridCognitionResult
from Core.provider_escalation import ProviderEscalationPolicy, ProviderEscalationRequest
from Core.response_composition import ResponseLanguage
from Core.developer_alpha_product_journey import AlphaJourneyEvidence
from Core.self_model import SelfModelSnapshot
from Core.self_query import SelfQuery
from Core.capability_gap import CapabilityGap
from Core.capability_knowledge_graph import CapabilityKnowledgeGraphSnapshot
from Core.operational_capability_readiness import OperationalCapabilityReadinessSnapshot
from Core.potential_capability import CapabilityRequirementKind, PotentialCapabilityAssessment, PotentialCapabilityDefinition
from Core.self_explanation import SelfCapabilityExplanation
from Core.lifecycle_state import CoreState


class CognitionCoreFacade:
    @property
    def cognition_status(self) -> CognitionServiceSnapshot:
        return self._cognition.snapshot

    def respond_with_local_cognition(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> HybridCognitionResult:
        """Use the deterministic Cognition path without provider escalation access."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Local cognition requests require READY Core state.")
        return self._aliz_domains.respond_with_local_cognition(
            statements, language=language
        )

    def respond_with_cognition(
        self,
        statements: tuple[CognitionStatement, ...],
        *,
        escalation_request: ProviderEscalationRequest | None = None,
        policy: ProviderEscalationPolicy | None = None,
        ai_request: AIInteractionRequest | None = None,
        model_version: str | None = None,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> HybridCognitionResult:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core cognition requests require READY state.")
        return self._cognition.respond(
            statements,
            escalation_request=escalation_request,
            policy=policy,
            ai_request=ai_request,
            model_version=model_version,
            language=language,
        )

    def inspect_self(self) -> SelfModelSnapshot:
        """Build a non-persistent snapshot of the Core's currently observable state."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can inspect itself only in READY state.")
            return self._self_model.inspect(self.runtime, core_state=self._state.value)

    def inspect_self_evidence(self) -> tuple[CognitionStatement, ...]:
        """Return current Self Model facts as sourced, non-persistent Cognition input."""
        return self._self_model_evidence.statements(self.inspect_self())

    def query_self(self, query: SelfQuery) -> tuple[CognitionStatement, ...]:
        """Select one explicit Self Model domain without calling a provider."""
        return self._self_queries.select(query, self.inspect_self_evidence())

    def inspect_capability_gaps(self) -> tuple[CapabilityGap, ...]:
        return self._capability_gaps.inspect(self.inspect_self())

    def inspect_capability_knowledge_graph(self) -> CapabilityKnowledgeGraphSnapshot:
        """Return a read-only, payloadless graph from current Core catalogs."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Capability graph inspection requires READY Core state.")
            runtime = self.runtime
            model = self._self_model.inspect(runtime, core_state=self._state.value)
            return self._capability_graph.build(
                self_model=model,
                capabilities=runtime.capabilities.all(),
                skills=self._skills.descriptors(),
                integrations=self._integrations.all(),
                contracts=self._operation_contracts.all(),
                owner_scope="local_owner" if self._identities.is_configured else "local_unconfigured",
                source_revision=f"constitution:{runtime.constitution.version}",
            )

    def describe_capability_knowledge_graph(self) -> Mapping[str, object]:
        """JSON-safe graph metadata for read-only Interaction surfaces."""
        return self.inspect_capability_knowledge_graph().describe()

    def inspect_operational_capability_readiness(self) -> OperationalCapabilityReadinessSnapshot:
        """Return current operational truth without granting execution authority."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Operational capability inspection requires READY Core state.")
            runtime = self.runtime
            platform = runtime.engine_runtime.discovery_snapshot.get("platform", {})
            return self._operational_capabilities.build(
                platform_snapshot=platform if isinstance(platform, Mapping) else {},
                capabilities=runtime.capabilities.all(),
                skills=self._skills.descriptors(),
                integrations=self._integrations.all(),
                contracts=self._operation_contracts.all(),
                maturity=self._capability_maturity,
            )

    def describe_operational_capability_readiness(self) -> Mapping[str, object]:
        """JSON-safe, payloadless readiness data for authorized Interaction surfaces."""
        return self.inspect_operational_capability_readiness().describe()

    def describe_developer_alpha_product_journey(self) -> Mapping[str, object]:
        """Expose readiness only; this cannot start, approve or execute anything."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Developer Alpha journey inspection requires READY Core state.")
            evidence = self._developer_alpha_journey_evidence
            if self._developer_alpha_journey_evidence_provider is not None:
                try:
                    evidence = self._developer_alpha_journey_evidence_provider()
                except (RuntimeError, ValueError, TypeError):
                    return self._unavailable_developer_alpha_journey(
                        "evidence_provider_failed"
                    )
                if not isinstance(evidence, AlphaJourneyEvidence):
                    return self._unavailable_developer_alpha_journey(
                        "evidence_provider_invalid"
                    )
            if evidence is None:
                return self._unavailable_developer_alpha_journey(
                    "evidence_not_configured"
                )
            return self._developer_alpha_journey.evaluate(evidence).describe()

    @staticmethod
    def _unavailable_developer_alpha_journey(reason: str) -> Mapping[str, object]:
        return MappingProxyType({
            "schema": "developer_alpha_product_journey.v1",
            "status": "not_configured",
            "technical_ready": False,
            "personally_accepted": False,
            "release_ready": False,
            "blockers": (reason,),
            "pending_personal_tests": (),
            "stages": (),
            "authority": "read_only_no_execution_authority",
        })

    def assess_potential_capability(
        self,
        definition: PotentialCapabilityDefinition,
    ) -> PotentialCapabilityAssessment:
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Potential capability assessment requires READY Core state.")
        available: set[tuple[CapabilityRequirementKind, str]] = set()
        for name, capability in self.runtime.capabilities.all().items():
            if capability.available:
                available.add((CapabilityRequirementKind.CAPABILITY, name))
        for descriptor in self._skills.descriptors():
            available.add((CapabilityRequirementKind.SKILL, descriptor.id))
        for descriptor in self._integrations.all():
            available.add((CapabilityRequirementKind.INTEGRATION, descriptor.integration_id))
        for contract in self._operation_contracts.all():
            available.add((CapabilityRequirementKind.OPERATION_CONTRACT, contract.action))
        platform_name = str(
            self.runtime.engine_runtime.discovery_snapshot.get("platform", {}).get("system", "")
        )
        if platform_name.casefold() == "darwin":
            available.add((CapabilityRequirementKind.PLATFORM, "macOS"))
        elif platform_name:
            available.add((CapabilityRequirementKind.PLATFORM, platform_name))
        return self._potential_capabilities.assess(definition, available=frozenset(available))

    def explain_capability_state(
        self,
        definitions: tuple[PotentialCapabilityDefinition, ...],
        *,
        language: ResponseLanguage = ResponseLanguage.HUNGARIAN,
    ) -> SelfCapabilityExplanation:
        current = tuple(
            name for name, capability in self.runtime.capabilities.all().items() if capability.available
        )
        assessments = tuple(self.assess_potential_capability(item) for item in definitions)
        return self._self_explanations.explain(
            current_capabilities=current,
            gaps=self.inspect_capability_gaps(),
            potentials=assessments,
            language=language,
        )
