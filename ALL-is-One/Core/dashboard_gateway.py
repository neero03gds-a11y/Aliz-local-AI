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
from Core.task_service import TaskStatus

if TYPE_CHECKING:
    from Core.core import Core


class DashboardOrigin(StrEnum):
    """Truth label used by every Dashboard domain."""

    LIVE = "live"
    UNKNOWN = "unknown"
    PLANNED = "planned"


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

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "id": self.id,
                "label": self.label,
                "origin": self.origin.value,
                "status": self.status,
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
                "generated_at": self.generated_at.isoformat(),
                "overview": dict(self.overview),
                "domains": tuple(domain.describe() for domain in self.domains),
            }
        )


class DashboardGateway:
    """Build a Dashboard read model through public Core boundaries only.

    It intentionally has no method that changes task state, approves an
    operation, sends provider data or calls an Integration.  Those paths stay
    in their existing Core contracts and can be added to a later, explicit
    Dashboard Interaction adapter.
    """

    def snapshot(self, core: "Core") -> DashboardSnapshot:
        """Read one bounded snapshot from a READY Core."""
        model = core.inspect_self()
        generated_at = datetime.now(timezone.utc)
        tasks = core.describe_tasks()
        task_counts = {status.value: 0 for status in TaskStatus}
        for task in tasks:
            status = task.get("status")
            if isinstance(status, str) and status in task_counts:
                task_counts[status] += 1
        telemetry = core.telemetry
        runtime_state = _entry(model, "runtime_state")
        integrity = model.integrity
        capabilities = _entry(model, "capabilities")
        component_status = {entry.name: entry.status.value for entry in model.components}
        ai_options = core.describe_ai_options()
        integrations = core.describe_integrations()
        session = _mapping(runtime_state.details.get("session_safety"))
        local_authentication = _mapping(runtime_state.details.get("local_platform_authentication"))

        domains = (
            DashboardDomain(
                "system", "Rendszer", DashboardOrigin.LIVE, str(runtime_state.details.get("core_state", "unknown")),
                runtime_state.source, runtime_state.observed_at,
                {"constitution_version": core.runtime.constitution.version, "decision_count": telemetry.decision_count},
            ),
            DashboardDomain(
                "security", "Biztonság és jogosultság", DashboardOrigin.LIVE,
                str(integrity.details.get("status", "unknown")), integrity.source, integrity.observed_at,
                {
                    "session_state": session.get("state", "unknown"),
                    "local_authentication": local_authentication.get("status", "not_implemented"),
                    "assurance": local_authentication.get("assurance", "none"),
                },
            ),
            DashboardDomain(
                "storage", "Context, tudás és tárhely", DashboardOrigin.LIVE,
                str(runtime_state.details.get("storage_status", "not_configured")), runtime_state.source,
                runtime_state.observed_at,
                {"memory": DashboardOrigin.PLANNED.value, "knowledge": DashboardOrigin.PLANNED.value},
            ),
            DashboardDomain(
                "platform", "Platform", DashboardOrigin.LIVE, "observed", capabilities.source,
                capabilities.observed_at, _capability_summary(capabilities),
            ),
            DashboardDomain(
                "ai", "AI providerek", DashboardOrigin.LIVE,
                str(runtime_state.details.get("ai", {}).get("provider_status", "not_configured")),
                runtime_state.source, runtime_state.observed_at,
                {"providers": tuple(_provider_summary(option) for option in ai_options)},
            ),
            DashboardDomain(
                "skills", "Skillek", DashboardOrigin.LIVE, component_status.get("skill_runtime", "unknown"),
                "skill_runtime", generated_at,
                {"declared_count": sum(1 for name in component_status if name.startswith("skill:"))},
            ),
            DashboardDomain(
                "integrations", "Integrációk", DashboardOrigin.LIVE, "declared", "integration_catalog", generated_at,
                {"registered_count": len(integrations), "platforms": tuple(sorted({str(item["platform"]) for item in integrations}))},
            ),
            DashboardDomain(
                "tasks", "Feladatok", DashboardOrigin.LIVE, "observed", "task_service", generated_at,
                {"total": len(tasks), "counts": task_counts},
            ),
            DashboardDomain(
                "monitors", "Monitorok", DashboardOrigin.UNKNOWN, "not_integrated", "dashboard_gateway", generated_at,
                {"reason": "A Dashboard monitor-adatforrása még nincs egységes Core szerződésben."},
            ),
            DashboardDomain(
                "communication", "Kommunikáció", DashboardOrigin.PLANNED, "not_integrated", "dashboard_gateway", generated_at,
                {"reason": "A hitelesített távoli kommunikáció későbbi workstream."},
            ),
        )
        return DashboardSnapshot(
            "dashboard_snapshot.v1",
            generated_at,
            {
                "origin": DashboardOrigin.LIVE.value,
                "core_state": runtime_state.details.get("core_state", "unknown"),
                "session_state": session.get("state", "unknown"),
                "pending_decision_count": sum(
                    1 for decision in core.decision_log if decision.status.value in {"proposed", "approval_required"}
                ),
                "last_event_observed": telemetry.last_event is not None,
            },
            domains,
        )


def _entry(snapshot: SelfModelSnapshot, name: str) -> SelfModelEntry:
    if name == "runtime_state":
        return snapshot.runtime_state
    if name == "capabilities":
        return snapshot.capabilities
    raise ValueError(f"Unsupported Dashboard self-model entry: {name}")


def _mapping(value: object) -> Mapping[str, object]:
    return value if isinstance(value, Mapping) else MappingProxyType({})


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


def _provider_summary(option: Mapping[str, object]) -> Mapping[str, object]:
    """Expose availability and route, never credentials or provider request content."""
    return {
        "provider_id": option.get("provider_id", "unknown"),
        "status": option.get("status", "unknown"),
        "data_route": option.get("data_route", "unknown"),
        "models": tuple(option.get("models", ())),
    }
