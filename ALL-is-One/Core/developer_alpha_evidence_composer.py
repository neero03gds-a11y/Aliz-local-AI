"""Live, bounded composition of Developer Alpha journey evidence."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from datetime import datetime, timezone

from Core.developer_alpha_evidence_sources import DeveloperAlphaEvidenceSources
from Core.developer_alpha_product_journey import (
    AlphaJourneyEvidence,
    DeveloperAlphaJourneyEvidenceBuilder,
)


class DeveloperAlphaEvidenceComposer:
    """Read current component facts without starting or mutating a component."""

    def __init__(
        self,
        *,
        runtime_report: Callable[[], Mapping[str, object]],
        core_state: Callable[[], str],
        dashboard_started: Callable[[], bool],
        dictation_catalog: Callable[[], Mapping[str, object] | None],
        voice_status: Callable[[], Mapping[str, object] | None],
        write_route_available: Callable[[], bool],
        shared_context_available: Callable[[], bool],
        action_review_available: Callable[[], bool],
        lifecycle_verification: Callable[[], Mapping[str, object]],
        distribution_verification: Callable[[], Mapping[str, object]],
        clock: Callable[[], datetime] = lambda: datetime.now(timezone.utc),
        sources: DeveloperAlphaEvidenceSources | None = None,
        builder: DeveloperAlphaJourneyEvidenceBuilder | None = None,
    ) -> None:
        self._runtime_report = runtime_report
        self._core_state = core_state
        self._dashboard_started = dashboard_started
        self._dictation_catalog = dictation_catalog
        self._voice_status = voice_status
        self._write_route_available = write_route_available
        self._shared_context_available = shared_context_available
        self._action_review_available = action_review_available
        self._lifecycle_verification = lifecycle_verification
        self._distribution_verification = distribution_verification
        self._clock = clock
        self._sources = sources or DeveloperAlphaEvidenceSources()
        self._builder = builder or DeveloperAlphaJourneyEvidenceBuilder()

    def __call__(self) -> AlphaJourneyEvidence:
        observed_at = self._clock()
        lifecycle = self._lifecycle_verification()
        distribution = self._distribution_verification()
        return self._builder.build(
            runtime=self._sources.runtime(
                self._runtime_report(),
                core_state=self._core_state(),
                dashboard_started=self._dashboard_started(),
                observed_at=observed_at,
            ),
            communication=self._sources.communication(
                write_route_available=self._write_route_available(),
                dictation_catalog=self._dictation_catalog(),
                voice_status=self._voice_status(),
                shared_context_available=self._shared_context_available(),
                observed_at=observed_at,
            ),
            operation=self._sources.operation(
                action_review_available=self._action_review_available(),
                approval_contract_schema="approval_outcome.v1",
                execution_contract_schema="action_execution.v1",
                audit_payload_free=True,
                observed_at=observed_at,
            ),
            lifecycle=self._sources.lifecycle(
                graceful_shutdown_tested=lifecycle.get("graceful_shutdown") is True,
                explicit_restart_tested=lifecycle.get("explicit_restart") is True,
                failure_publication_tested=lifecycle.get("failure_state_published") is True,
                startup_rollback_tested=lifecycle.get("startup_rollback") is True,
                observed_at=observed_at,
            ),
            distribution=self._sources.distribution(
                candidate_preflight=_mapping(distribution.get("candidate_preflight")),
                installation_verification=_mapping(
                    distribution.get("installation_verification")
                ),
                update_verified=distribution.get("update_verified") is True,
                rollback_verified=distribution.get("rollback_verified") is True,
                user_data_preserved=distribution.get("user_data_preserved") is True,
                observed_at=observed_at,
            ),
            evaluated_at=observed_at,
        )


def _mapping(value: object) -> Mapping[str, object]:
    return value if isinstance(value, Mapping) else {}
