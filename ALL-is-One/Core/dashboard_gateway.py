"""Core-owned, read-only Dashboard view model boundary.

The Dashboard is an Interaction surface.  It must not obtain platform,
provider, storage or Integration handles directly.  This gateway turns only
already-public Core facts into a bounded snapshot that a future static or
orbital UI can render.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from types import MappingProxyType
from typing import TYPE_CHECKING, Mapping

from Core.self_model import SelfModelEntry, SelfModelSnapshot
from Core.records import RecordType
from Core.task_service import TaskStatus
from Core.display_localization import (
    DisplayLocale,
    localized_count_labels,
    localized_status_label,
    localized_text,
    normalize_display_locale,
)

if TYPE_CHECKING:
    from Core.core import Core


class DashboardOrigin(StrEnum):
    """Truth label used by every Dashboard domain."""

    LIVE = "live"
    PREVIEW = "preview"
    VISION = "vision"
    RESTRICTED = "restricted"
    UNKNOWN = "unknown"
    PLANNED = "planned"
    ERROR = "error"


@dataclass(frozen=True, slots=True)
class DashboardDomain:
    """One bounded, non-executable area of the Dashboard system map."""

    id: str
    label: str
    origin: DashboardOrigin
    status: str
    source: str
    observed_at: datetime
    details: Mapping[str, object]

    def __post_init__(self) -> None:
        if not self.id.strip() or not self.label.strip() or not self.status.strip() or not self.source.strip():
            raise ValueError("Dashboard domains require an identity, label, status and source.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Dashboard domain timestamps must be timezone-aware.")
        object.__setattr__(self, "details", MappingProxyType(dict(self.details)))

    def describe(
        self, locale: str | DisplayLocale | None = None
    ) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "id": self.id,
                "label": self.label,
                "origin": self.origin.value,
                "origin_label": localized_status_label(self.origin, locale),
                "status": self.status,
                "status_label": localized_status_label(self.status, locale),
                "source": self.source,
                "observed_at": self.observed_at.isoformat(),
                "details": dict(self.details),
            }
        )


@dataclass(frozen=True, slots=True)
class DashboardSnapshot:
    """One immutable, local-only view of Core facts for Dashboard rendering."""

    schema: str
    generated_at: datetime
    overview: Mapping[str, object]
    domains: tuple[DashboardDomain, ...]
    locale: DisplayLocale = DisplayLocale.HUNGARIAN

    def __post_init__(self) -> None:
        if self.schema != "dashboard_snapshot.v1":
            raise ValueError("Dashboard snapshots require the supported schema.")
        if self.generated_at.tzinfo is None:
            raise ValueError("Dashboard snapshot timestamps must be timezone-aware.")
        object.__setattr__(self, "overview", MappingProxyType(dict(self.overview)))

    def describe(self) -> Mapping[str, object]:
        """Return JSON-safe data only; no handles, credentials or paths."""
        return MappingProxyType(
            {
                "schema": self.schema,
                "locale": self.locale.value,
                "generated_at": self.generated_at.isoformat(),
                "overview": dict(self.overview),
                "domains": tuple(domain.describe(self.locale) for domain in self.domains),
            }
        )


class DashboardGateway:
    """Build a Dashboard read model through public Core boundaries only.

    It intentionally has no method that changes task state, approves an
    operation, sends provider data or calls an Integration.  Those paths stay
    in their existing Core contracts and can be added to a later, explicit
    Dashboard Interaction adapter.
    """

    def snapshot(
        self, core: "Core", *, locale: str | DisplayLocale | None = None
    ) -> DashboardSnapshot:
        """Read one bounded snapshot from a READY Core."""
        selected_locale = normalize_display_locale(locale)
        model = core.inspect_self()
        generated_at = datetime.now(timezone.utc)
        tasks = core.describe_tasks(locale=selected_locale.value)
        context_review_count = core.pending_task_context_review_count()
        task_counts = {status.value: 0 for status in TaskStatus}
        for task in tasks:
            status = task.get("status")
            if isinstance(status, str) and status in task_counts:
                task_counts[status] += 1
        telemetry = core.telemetry
        decisions = core.decision_log
        executions = core.action_executions
        runtime_state = _entry(model, "runtime_state")
        integrity = model.integrity
        capabilities = _entry(model, "capabilities")
        component_status = {entry.name: entry.status.value for entry in model.components}
        ai_options = core.describe_ai_options()
        integrations = core.describe_integrations()
        session = _mapping(runtime_state.details.get("session_safety"))
        local_authentication = _mapping(runtime_state.details.get("local_platform_authentication"))
        security_origin = (
            DashboardOrigin.RESTRICTED if session.get("state") == "restricted" else DashboardOrigin.LIVE
        )

        monitor_domain = _monitor_domain(core, generated_at, selected_locale)
        local_ai_domain, speech_domain = _communication_capability_domains(
            core, generated_at, selected_locale
        )
        readiness_domain = _capability_readiness_domain(
            core, generated_at, selected_locale
        )
        alpha_journey_domain = _alpha_journey_domain(
            core, generated_at, selected_locale
        )
        integrity_domain = _integrity_domain(integrity, selected_locale)
        session_domain = _session_domain(
            session, local_authentication, runtime_state.observed_at, selected_locale
        )
        foundation_knowledge = core.describe_foundation_knowledge_dashboard()
        foundation_status = str(foundation_knowledge.get("status", "not_configured"))
        foundation_label = str(
            foundation_knowledge.get(
                "label", "Alaptudás" if selected_locale is DisplayLocale.HUNGARIAN else "Foundation Knowledge"
            )
        )
        domains = (
            DashboardDomain(
                "system", localized_text("domain.system", selected_locale), DashboardOrigin.LIVE, str(runtime_state.details.get("core_state", "unknown")),
                runtime_state.source, runtime_state.observed_at,
                {"constitution_version": core.runtime.constitution.version, "decision_count": telemetry.decision_count},
            ),
            DashboardDomain(
                "security", localized_text("domain.security", selected_locale), security_origin,
                str(integrity.details.get("technical_status", "unknown")), integrity.source, integrity.observed_at,
                {
                    "session_state": session.get("state", "unknown"),
                    "local_authentication": local_authentication.get("status", "not_implemented"),
                    "assurance": local_authentication.get("assurance", "none"),
                },
            ),
            session_domain,
            _owner_domain(core, generated_at, selected_locale),
            DashboardDomain(
                "storage", localized_text("domain.storage", selected_locale), DashboardOrigin.LIVE,
                str(runtime_state.details.get("storage_status", "not_configured")), runtime_state.source,
                runtime_state.observed_at,
                _storage_summary(core, context_review_count, selected_locale),
            ),
            DashboardDomain(
                "foundation_knowledge", foundation_label,
                DashboardOrigin.LIVE if foundation_status == "verified" else DashboardOrigin.UNKNOWN,
                foundation_status, "foundation_knowledge", generated_at,
                dict(foundation_knowledge),
            ),
            DashboardDomain(
                "platform", localized_text("domain.platform", selected_locale), DashboardOrigin.LIVE, "observed", capabilities.source,
                capabilities.observed_at, _capability_summary(capabilities),
            ),
            readiness_domain,
            alpha_journey_domain,
            integrity_domain,
            DashboardDomain(
                "ai", localized_text("domain.ai", selected_locale), DashboardOrigin.LIVE,
                str(runtime_state.details.get("ai", {}).get("provider_status", "not_configured")),
                runtime_state.source, runtime_state.observed_at,
                {
                    "providers": tuple(
                        _provider_summary(option, selected_locale) for option in ai_options
                    )
                },
            ),
            local_ai_domain,
            speech_domain,
            DashboardDomain(
                "skills", localized_text("domain.skills", selected_locale), DashboardOrigin.LIVE, component_status.get("skill_runtime", "unknown"),
                "skill_runtime", generated_at,
                {
                    "declared_count": sum(1 for name in component_status if name.startswith("skill:")),
                    "items": tuple(
                        {"id": name.removeprefix("skill:"), "status": status}
                        for name, status in sorted(component_status.items())
                        if name.startswith("skill:")
                    ),
                },
            ),
            DashboardDomain(
                "integrations", localized_text("domain.integrations", selected_locale), DashboardOrigin.LIVE, "declared", "integration_catalog", generated_at,
                {
                    "registered_count": len(integrations),
                    "platforms": tuple(sorted({str(item["platform"]) for item in integrations})),
                    "items": tuple(
                        {
                            "id": str(item["integration_id"]),
                            "label": str(item["label"]),
                            "platform": str(item["platform"]),
                            "operation_count": len(tuple(item["operation_ids"])),
                            "visible_execution": bool(item["visible_execution"]),
                        }
                        for item in integrations
                    ),
                },
            ),
            DashboardDomain(
                "tasks", localized_text("domain.tasks", selected_locale), DashboardOrigin.LIVE, "observed", "task_service", generated_at,
                {
                    "total": len(tasks),
                    "counts": task_counts,
                    "count_labels": localized_count_labels(task_counts, selected_locale),
                    "items": tuple(tasks[:20]),
                },
            ),
            DashboardDomain(
                "activity", localized_text("domain.activity", selected_locale), DashboardOrigin.LIVE, "ephemeral", "core_audit_logs", generated_at,
                {
                    "decision_count": len(decisions),
                    "execution_count": len(executions),
                    "last_decision": _decision_summary(decisions[-1], selected_locale) if decisions else None,
                    "last_execution": _execution_summary(executions[-1], selected_locale) if executions else None,
                    "last_platform_event": _event_summary(telemetry.last_event, selected_locale),
                },
            ),
            DashboardDomain(
                "proposals", localized_text("domain.proposals", selected_locale), DashboardOrigin.LIVE, "observed", "decision_audit_log", generated_at,
                {
                    "pending_count": sum(1 for decision in decisions if _is_visible_proposal(decision)),
                    "items": tuple(
                        _proposal_summary(decision, selected_locale)
                        for decision in decisions
                        if _is_visible_proposal(decision)
                    )[-10:],
                },
            ),
            monitor_domain,
            DashboardDomain(
                "communication", localized_text("domain.communication", selected_locale), DashboardOrigin.PLANNED, "not_integrated", "dashboard_gateway", generated_at,
                {"reason": localized_text("reason.communication_planned", selected_locale)},
            ),
        )
        return DashboardSnapshot(
            "dashboard_snapshot.v1",
            generated_at,
            {
                "origin": DashboardOrigin.LIVE.value,
                "origin_label": localized_status_label(DashboardOrigin.LIVE, selected_locale),
                "core_state": runtime_state.details.get("core_state", "unknown"),
                "core_state_label": localized_status_label(
                    str(runtime_state.details.get("core_state", "unknown")), selected_locale
                ),
                "session_state": session.get("state", "unknown"),
                "session_state_label": localized_status_label(
                    str(session.get("state", "unknown")), selected_locale
                ),
                "pending_decision_count": sum(1 for decision in decisions if _is_visible_proposal(decision)),
                "last_event_observed": telemetry.last_event is not None,
            },
            domains,
            selected_locale,
        )


def _entry(snapshot: SelfModelSnapshot, name: str) -> SelfModelEntry:
    if name == "runtime_state":
        return snapshot.runtime_state
    if name == "capabilities":
        return snapshot.capabilities
    raise ValueError(f"Unsupported Dashboard self-model entry: {name}")


def _mapping(value: object) -> Mapping[str, object]:
    return value if isinstance(value, Mapping) else MappingProxyType({})


def _monitor_domain(
    core: "Core", observed_at: datetime, locale: DisplayLocale
) -> DashboardDomain:
    """Read one fresh, aggregate Platform snapshot and fail closed when absent."""
    try:
        snapshot = core.runtime.engine_runtime.platform.read_operational_snapshot()
        described = snapshot.describe()
    except (NotImplementedError, RuntimeError, OSError, ValueError):
        return DashboardDomain(
            "monitors",
            localized_text("domain.monitors", locale),
            DashboardOrigin.UNKNOWN,
            "unavailable",
            "platform.operational_snapshot",
            observed_at,
            {"reason": localized_text("reason.monitors_unavailable", locale)},
        )
    metrics = tuple(_monitor_metric(item) for item in described.get("metrics", ()))
    available_count = sum(1 for item in metrics if item["status"] == "observed")
    snapshot_time = _aware_datetime(described.get("observed_at"), observed_at)
    return DashboardDomain(
        "monitors",
        localized_text("domain.monitors", locale),
        DashboardOrigin.LIVE,
        "observed" if available_count else "unavailable",
        str(described.get("source", "platform.operational_snapshot")),
        snapshot_time,
        {
            "schema": described.get("schema", "platform_operational_snapshot.v1"),
            "platform_id": described.get("platform_id", "unknown"),
            "available_count": available_count,
            "metrics": metrics,
        },
    )


def _communication_capability_domains(
    core: "Core", observed_at: datetime, locale: DisplayLocale
) -> tuple[DashboardDomain, DashboardDomain]:
    """Expose startup discovery facts without command, path or content payloads."""
    discovery = core.runtime.engine_runtime.discovery_snapshot
    ai = _mapping(discovery.get("ai"))
    voice = _mapping(discovery.get("voice"))
    ai_evidence = _mapping(ai.get("evidence"))
    voice_evidence = _mapping(voice.get("evidence"))
    runtimes = tuple(
        _local_ai_runtime(item)
        for item in ai.get("runtimes", ())
        if isinstance(item, Mapping)
    )
    ai_time = _aware_datetime(ai_evidence.get("observed_at"), observed_at)
    voice_time = _aware_datetime(voice_evidence.get("observed_at"), observed_at)
    ai_source = str(ai_evidence.get("source") or "platform.discovery")
    voice_source = str(voice_evidence.get("source") or "platform.discovery")
    speech_output = _mapping(voice.get("speech_output"))
    speech_input = _mapping(voice.get("speech_input"))
    speech_permission = _mapping(voice.get("speech_input_permission"))
    credential_store = _mapping(voice.get("credential_store"))
    voices = tuple(
        item for item in speech_output.get("voices", ()) if isinstance(item, Mapping)
    )
    recognizers = tuple(
        item for item in speech_input.get("recognizers", ()) if isinstance(item, Mapping)
    )
    microphones = tuple(
        item for item in speech_input.get("microphones", ()) if isinstance(item, Mapping)
    )
    local_ai = DashboardDomain(
        "local_ai",
        localized_text("domain.local_ai", locale),
        DashboardOrigin.LIVE if ai_evidence else DashboardOrigin.UNKNOWN,
        "observed" if ai_evidence else "unavailable",
        ai_source,
        ai_time,
        {
            "platform": str(ai.get("platform", "unknown")),
            "available": ai.get("available") is True,
            "runtime_count": len(runtimes),
            "available_count": sum(1 for item in runtimes if item["available"] is True),
            "runtimes": runtimes,
            "prompt_sent": False,
            "inference_started": False,
            "download_started": False,
            "execution_enabled": False,
        },
    )
    speech = DashboardDomain(
        "speech",
        localized_text("domain.speech", locale),
        DashboardOrigin.LIVE if voice_evidence else DashboardOrigin.UNKNOWN,
        "observed" if voice_evidence else "unavailable",
        voice_source,
        voice_time,
        {
            "platform": str(voice.get("platform", "unknown")),
            "speech_output_available": speech_output.get("available") is True,
            "voice_count": len(voices),
            "locales": tuple(sorted({str(item.get("locale")) for item in voices if item.get("locale")})),
            "speech_input_available": speech_input.get("available") is True,
            "speech_input_permission": str(
                speech_input.get("permission")
                or speech_permission.get("status")
                or "unknown"
            ),
            "microphone_count": len(microphones),
            "recognizers": tuple(
                sorted(str(item.get("recognizer_id")) for item in recognizers if item.get("recognizer_id"))
            ),
            "credential_store_available": credential_store.get("available") is True,
            "continuous_listening": False,
            "audio_captured": False,
            "credential_read": False,
            "execution_enabled": False,
        },
    )
    return local_ai, speech


def _local_ai_runtime(value: Mapping[str, object]) -> Mapping[str, object]:
    """Strip executable paths and endpoints from one local-AI runtime fact."""
    return MappingProxyType(
        {
            "runtime_id": str(value.get("runtime_id", "unknown")),
            "available": value.get("available") is True,
            "endpoint_reachable": value.get("endpoint_reachable") is True,
            "evidence_source": str(value.get("evidence_source", "unknown")),
            "reason": str(value.get("reason", "unknown")),
        }
    )


def _capability_readiness_domain(
    core: "Core", observed_at: datetime, locale: DisplayLocale
) -> DashboardDomain:
    """Project the shared readiness contract without evidence prose or authority."""
    try:
        readiness = core.describe_operational_capability_readiness()
    except (RuntimeError, ValueError):
        return DashboardDomain(
            "capability_maturity",
            localized_text("domain.capability_maturity", locale),
            DashboardOrigin.UNKNOWN,
            "unavailable", "core_operational_capability_readiness", observed_at,
            {"authority": "read_only_no_execution_authority", "items": ()},
        )
    items = tuple(
        _readiness_item(item)
        for item in readiness.get("items", ())
        if isinstance(item, Mapping)
    )
    return DashboardDomain(
        "capability_maturity",
        localized_text("domain.capability_maturity", locale),
        DashboardOrigin.LIVE,
        "observed", str(readiness.get("source", "core_operational_capability_readiness")),
        _aware_datetime(readiness.get("generated_at"), observed_at),
        {
            "schema": str(readiness.get("schema", "operational_capability_readiness.v1")),
            "snapshot_id": str(readiness.get("snapshot_id", "unknown")),
            "current_platform": str(readiness.get("current_platform", "unknown")),
            "authority": "read_only_no_execution_authority",
            "counts": dict(_mapping(readiness.get("counts"))),
            "items": items,
        },
    )


def _alpha_journey_domain(
    core: "Core", observed_at: datetime, locale: DisplayLocale
) -> DashboardDomain:
    journey = core.describe_developer_alpha_product_journey()
    status = (
        "release_ready" if journey.get("release_ready") is True
        else "technical_ready" if journey.get("technical_ready") is True
        else str(journey.get("status", "blocked"))
    )
    label = "Developer Alpha termékút" if locale is DisplayLocale.HUNGARIAN else "Developer Alpha product journey"
    origin = DashboardOrigin.LIVE if status != "not_configured" else DashboardOrigin.UNKNOWN
    return DashboardDomain(
        "developer_alpha_journey", label, origin, status,
        "core_developer_alpha_product_journey", observed_at, dict(journey),
    )


def _readiness_item(value: Mapping[str, object]) -> Mapping[str, object]:
    allowed = (
        "capability_id", "category", "availability", "current_platform",
        "target_platform", "requestable_now", "execution_requires_approval",
        "os_permission_required", "readiness", "evidence_status", "source",
        "reason_code",
    )
    return MappingProxyType({key: value.get(key) for key in allowed})


def _integrity_domain(
    entry: SelfModelEntry, locale: DisplayLocale
) -> DashboardDomain:
    """Expose integrity totals and provenance, never file paths or digests."""
    details = entry.details
    return DashboardDomain(
        "integrity",
        localized_text("domain.integrity", locale),
        DashboardOrigin.LIVE,
        str(details.get("technical_status", "unknown")), entry.source,
        entry.observed_at,
        {
            "technical_status": str(details.get("technical_status", "unknown")),
            "trust_status": str(details.get("trust_status", "unknown")),
            "manifest_version": details.get("manifest_version"),
            "component_count": details.get("component_count", 0),
            "issue_count": details.get("issue_count", 0),
        },
    )


def _session_domain(
    session: Mapping[str, object],
    local_authentication: Mapping[str, object],
    fallback: datetime,
    locale: DisplayLocale,
) -> DashboardDomain:
    """Expose the Core-normalized session fact with its own provenance."""
    state = str(session.get("state", "unknown"))
    source = str(session.get("source") or "core_session_safety")
    origin = (
        DashboardOrigin.RESTRICTED
        if state == "restricted"
        else DashboardOrigin.LIVE
        if state == "active"
        else DashboardOrigin.UNKNOWN
    )
    return DashboardDomain(
        "session", localized_text("domain.session", locale), origin, state, source,
        _aware_datetime(session.get("observed_at"), fallback),
        {
            "state": state,
            "local_authentication": str(
                local_authentication.get("status", "not_implemented")
            ),
            "assurance": str(local_authentication.get("assurance", "none")),
        },
    )


def _monitor_metric(value: object) -> Mapping[str, object]:
    """Allow only the stable, payload-free operational metric fields."""
    item = _mapping(value)
    details = _mapping(item.get("details"))
    allowed_details = {
        "physical_cores", "logical_cores", "frequency_mhz",
        "used_bytes", "available_bytes", "free_bytes", "total_bytes",
        "active_interface_count", "interface_count", "plugged_in",
        "seconds_remaining", "sensor_count",
    }
    return MappingProxyType(
        {
            "metric_id": str(item.get("metric_id", "unknown")),
            "status": str(item.get("status", "unknown")),
            "value": item.get("value") if isinstance(item.get("value"), (int, float, bool)) else None,
            "unit": str(item.get("unit", "unknown")),
            "details": {
                key: details[key]
                for key in sorted(allowed_details.intersection(details))
                if isinstance(details[key], (int, float, bool)) or details[key] is None
            },
        }
    )


def _aware_datetime(value: object, fallback: datetime) -> datetime:
    if not isinstance(value, str):
        return fallback
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return fallback
    return parsed if parsed.tzinfo is not None else fallback


def _capability_summary(entry: SelfModelEntry) -> Mapping[str, object]:
    """Keep the Dashboard summary bounded: never export discovery details or paths."""
    available: list[str] = []
    unavailable: list[str] = []
    for name, value in entry.details.items():
        details = _mapping(value)
        if details.get("available") is True:
            available.append(name)
        else:
            unavailable.append(name)
    return {"available": tuple(sorted(available)), "unavailable": tuple(sorted(unavailable))}


def _provider_summary(
    option: Mapping[str, object], locale: DisplayLocale
) -> Mapping[str, object]:
    """Expose availability and route, never credentials or provider request content."""
    return {
        "provider_id": option.get("provider_id", "unknown"),
        "status": option.get("status", "unknown"),
        "status_label": localized_status_label(str(option.get("status", "unknown")), locale),
        "data_route": option.get("data_route", "unknown"),
        "models": tuple(option.get("models", ())),
    }


def _storage_summary(
    core: "Core", context_review_count: int, locale: DisplayLocale
) -> Mapping[str, object]:
    """Describe record classes by count only; record content never reaches the UI."""
    if not core.identities.is_configured:
        return {
            "context_review_pending": context_review_count,
            "record_visibility": "not_configured",
            "record_visibility_label": localized_status_label("not_configured", locale),
            "memory_behavior": DashboardOrigin.PLANNED.value,
            "knowledge_behavior": DashboardOrigin.PLANNED.value,
        }
    records = core.records.query(core.identities.owner.id)
    counts = {record_type.value: 0 for record_type in RecordType}
    for record in records:
        counts[record.metadata.record_type.value] += 1
    return {
        "context_review_pending": context_review_count,
        "record_visibility": "owner_local",
        "record_visibility_label": localized_text("visibility.owner_local", locale),
        "record_counts": counts,
        "memory_behavior": DashboardOrigin.PLANNED.value,
        "knowledge_behavior": DashboardOrigin.PLANNED.value,
    }


def _owner_domain(
    core: "Core", observed_at: datetime, locale: DisplayLocale
) -> DashboardDomain:
    """Return local profile presentation facts, never identity or OS credentials."""
    if not core.identities.is_configured:
        return DashboardDomain(
            "owner_session", localized_text("domain.owner_session", locale), DashboardOrigin.UNKNOWN,
            "not_configured", "identity_registry", observed_at,
            {"configured": False},
        )
    owner = core.identities.owner
    return DashboardDomain(
        "owner_session", localized_text("domain.owner_session", locale), DashboardOrigin.LIVE,
        "configured", "identity_registry", observed_at,
        {
            "configured": True,
            "display_name": owner.display_name,
            "role": owner.role.value,
            "recovery_plan": core.identities.recovery_plan_state.value,
        },
    )


def _decision_summary(
    decision: object, locale: DisplayLocale
) -> Mapping[str, object] | None:
    """Provide event semantics, never request parameters or free-form reasons."""
    if decision is None:
        return None
    return {
        "status": decision.status.value,
        "status_label": localized_status_label(decision.status, locale),
        "risk": decision.risk.value,
        "risk_label": localized_status_label(decision.risk, locale),
        "approval_status": decision.approval_status.value,
        "approval_status_label": localized_status_label(decision.approval_status, locale),
        "occurred_at": decision.timestamp.isoformat(),
    }


def _execution_summary(
    result: object, locale: DisplayLocale
) -> Mapping[str, object] | None:
    """Expose the outcome class but not operation parameters or result reason."""
    if result is None:
        return None
    return {
        "status": result.status.value,
        "status_label": localized_status_label(result.status, locale),
        "action": result.action,
        "capability": result.capability,
        "occurred_at": result.occurred_at.isoformat(),
    }


def _event_summary(event: object, locale: DisplayLocale) -> Mapping[str, object] | None:
    """Expose stable event metadata only; payload and metadata stay in Platform."""
    if event is None:
        return None
    return {
        "source": event.source,
        "category": event.category.value,
        "category_label": localized_status_label(event.category, locale),
        "type": event.type,
        "severity": event.severity.value,
        "severity_label": localized_status_label(event.severity, locale),
        "occurred_at": event.timestamp.isoformat(),
    }


def _is_visible_proposal(decision: object) -> bool:
    """A Dashboard can list a proposal, but must not turn it into authority."""
    return decision.status.value in {"proposed", "approval_required"} and decision.action_proposal is not None


def _proposal_summary(decision: object, locale: DisplayLocale) -> Mapping[str, object]:
    """Expose a review card without request parameters, reasons or identity data."""
    proposal = decision.action_proposal
    return {
        "decision_id": decision.id,
        "status": decision.status.value,
        "status_label": localized_status_label(decision.status, locale),
        "risk": decision.risk.value,
        "risk_label": localized_status_label(decision.risk, locale),
        "approval_status": decision.approval_status.value,
        "approval_status_label": localized_status_label(decision.approval_status, locale),
        "action": proposal.action,
        "capability": proposal.capability,
        "policy_level": (
            decision.policy_requirements.level.value if decision.policy_requirements is not None else "not_classified"
        ),
        "occurred_at": decision.timestamp.isoformat(),
    }
