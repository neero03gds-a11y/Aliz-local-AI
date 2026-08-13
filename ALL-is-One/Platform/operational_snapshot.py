"""Payload-free, read-only operational metrics shared by platform adapters.

The Dashboard needs current machine facts, but it must not learn process names,
network addresses, mount paths or other personal content.  This module keeps
that boundary in Platform and returns only bounded aggregate measurements.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import os
from types import MappingProxyType
from typing import Any, Callable, Mapping

import psutil


@dataclass(frozen=True, slots=True)
class OperationalMetric:
    """One aggregate machine measurement with an explicit availability state."""

    metric_id: str
    status: str
    value: float | int | bool | None
    unit: str
    details: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.metric_id.strip() or self.status not in {"observed", "unknown"}:
            raise ValueError("Operational metrics require an id and a supported status.")
        if not self.unit.strip():
            raise ValueError("Operational metrics require a unit.")
        if self.status == "unknown" and self.value is not None:
            raise ValueError("Unknown operational metrics cannot claim a value.")
        object.__setattr__(self, "details", MappingProxyType(dict(self.details)))

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "metric_id": self.metric_id,
                "status": self.status,
                "value": self.value,
                "unit": self.unit,
                "details": dict(self.details),
            }
        )


@dataclass(frozen=True, slots=True)
class OperationalSnapshot:
    """A fresh, non-persistent collection of payload-free host metrics."""

    schema: str
    platform_id: str
    source: str
    observed_at: datetime
    metrics: tuple[OperationalMetric, ...]

    def __post_init__(self) -> None:
        if self.schema != "platform_operational_snapshot.v1":
            raise ValueError("Unsupported operational snapshot schema.")
        if not self.platform_id.strip() or not self.source.strip():
            raise ValueError("Operational snapshots require platform and source labels.")
        if self.observed_at.tzinfo is None:
            raise ValueError("Operational snapshot timestamps must be timezone-aware.")
        identifiers = tuple(item.metric_id for item in self.metrics)
        if len(identifiers) != len(set(identifiers)):
            raise ValueError("Operational snapshots cannot contain duplicate metrics.")

    def describe(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "schema": self.schema,
                "platform_id": self.platform_id,
                "source": self.source,
                "observed_at": self.observed_at.isoformat(),
                "metrics": tuple(item.describe() for item in self.metrics),
            }
        )


class OperationalSnapshotCollector:
    """Collect current aggregate metrics without retaining samples or payloads."""

    def __init__(
        self,
        platform_id: str,
        *,
        system: Any = psutil,
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        if not platform_id.strip():
            raise ValueError("An operational collector requires a platform id.")
        self._platform_id = platform_id
        self._system = system
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    def collect(self) -> OperationalSnapshot:
        memory = self._safe(self._system.virtual_memory)
        storage = self._safe(lambda: self._system.disk_usage(self._system_root()))
        network_stats = self._safe(self._system.net_if_stats)
        battery = self._safe(getattr(self._system, "sensors_battery", lambda: None))
        temperatures = self._safe(getattr(self._system, "sensors_temperatures", lambda: {}))
        process_ids = self._safe(self._system.pids)
        frequency = self._safe(self._system.cpu_freq)
        cpu_percent = self._safe(lambda: self._system.cpu_percent(interval=0.05))

        metrics = (
            self._number_metric(
                "cpu", cpu_percent, "percent",
                {
                    "physical_cores": self._safe(lambda: self._system.cpu_count(logical=False)),
                    "logical_cores": self._safe(lambda: self._system.cpu_count(logical=True)),
                    "frequency_mhz": getattr(frequency, "current", None),
                },
            ),
            self._number_metric(
                "memory", getattr(memory, "percent", None), "percent",
                {
                    "used_bytes": getattr(memory, "used", None),
                    "available_bytes": getattr(memory, "available", None),
                    "total_bytes": getattr(memory, "total", None),
                },
            ),
            self._number_metric(
                "storage", getattr(storage, "percent", None), "percent",
                {
                    "used_bytes": getattr(storage, "used", None),
                    "free_bytes": getattr(storage, "free", None),
                    "total_bytes": getattr(storage, "total", None),
                },
            ),
            self._network_metric(network_stats),
            self._battery_metric(battery),
            self._temperature_metric(temperatures),
            self._number_metric(
                "processes",
                len(process_ids) if process_ids is not None else None,
                "count",
                {},
            ),
        )
        return OperationalSnapshot(
            "platform_operational_snapshot.v1",
            self._platform_id,
            "platform.psutil.aggregate",
            self._clock(),
            metrics,
        )

    def _system_root(self) -> str:
        # psutil accepts the current system root on every supported platform;
        # the path is deliberately never included in the returned snapshot.
        return os.path.abspath(os.sep)

    @staticmethod
    def _safe(function: Callable[[], Any]) -> Any:
        try:
            return function()
        except (AttributeError, OSError, PermissionError, RuntimeError):
            return None

    @staticmethod
    def _number_metric(
        metric_id: str,
        value: object,
        unit: str,
        details: Mapping[str, object],
    ) -> OperationalMetric:
        observed = isinstance(value, (int, float)) and not isinstance(value, bool)
        return OperationalMetric(
            metric_id,
            "observed" if observed else "unknown",
            value if observed else None,
            unit,
            details if observed else {},
        )

    @staticmethod
    def _network_metric(stats: object) -> OperationalMetric:
        if not isinstance(stats, Mapping):
            return OperationalMetric("network", "unknown", None, "count")
        states = tuple(
            bool(getattr(item, "isup", False))
            for name, item in stats.items()
            if str(name).casefold() not in {"lo", "lo0"}
        )
        return OperationalMetric(
            "network",
            "observed",
            sum(states),
            "count",
            {"active_interface_count": sum(states), "interface_count": len(states)},
        )

    @staticmethod
    def _battery_metric(battery: object) -> OperationalMetric:
        percent = getattr(battery, "percent", None)
        if not isinstance(percent, (int, float)) or isinstance(percent, bool):
            return OperationalMetric("battery", "unknown", None, "percent")
        return OperationalMetric(
            "battery",
            "observed",
            percent,
            "percent",
            {
                "plugged_in": getattr(battery, "power_plugged", None),
                "seconds_remaining": getattr(battery, "secsleft", None),
            },
        )

    @staticmethod
    def _temperature_metric(temperatures: object) -> OperationalMetric:
        if not isinstance(temperatures, Mapping):
            return OperationalMetric("temperature", "unknown", None, "celsius")
        values = tuple(
            float(current)
            for entries in temperatures.values()
            if isinstance(entries, (tuple, list))
            for item in entries
            if isinstance((current := getattr(item, "current", None)), (int, float))
            and not isinstance(current, bool)
        )
        if not values:
            return OperationalMetric("temperature", "unknown", None, "celsius")
        return OperationalMetric(
            "temperature", "observed", max(values), "celsius", {"sensor_count": len(values)}
        )
