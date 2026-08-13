from __future__ import annotations

from datetime import datetime, timezone
from types import SimpleNamespace

from Platform.operational_snapshot import OperationalSnapshotCollector


NOW = datetime(2026, 8, 13, 10, 0, tzinfo=timezone.utc)


class FakeSystem:
    @staticmethod
    def virtual_memory():
        return SimpleNamespace(percent=37.5, used=6, available=10, total=16)

    @staticmethod
    def disk_usage(_path: str):
        return SimpleNamespace(percent=62.0, used=620, free=380, total=1000)

    @staticmethod
    def net_if_stats():
        return {
            "lo0": SimpleNamespace(isup=True),
            "en0": SimpleNamespace(isup=True),
            "utun0": SimpleNamespace(isup=False),
        }

    @staticmethod
    def sensors_battery():
        return SimpleNamespace(percent=84.0, power_plugged=True, secsleft=-2)

    @staticmethod
    def sensors_temperatures():
        return {"core": [SimpleNamespace(current=48.0), SimpleNamespace(current=52.0)]}

    @staticmethod
    def pids():
        return [1, 2, 3]

    @staticmethod
    def cpu_freq():
        return SimpleNamespace(current=2400.0)

    @staticmethod
    def cpu_percent(*, interval: float):
        assert interval == 0.05
        return 28.0

    @staticmethod
    def cpu_count(*, logical: bool):
        return 8 if logical else 4


def test_operational_snapshot_is_deterministic_and_payload_free() -> None:
    snapshot = OperationalSnapshotCollector(
        "macos", system=FakeSystem(), clock=lambda: NOW
    ).collect().describe()

    assert snapshot["schema"] == "platform_operational_snapshot.v1"
    assert snapshot["platform_id"] == "macos"
    assert snapshot["observed_at"] == NOW.isoformat()
    metrics = {item["metric_id"]: item for item in snapshot["metrics"]}
    assert metrics["cpu"]["value"] == 28.0
    assert metrics["memory"]["value"] == 37.5
    assert metrics["storage"]["value"] == 62.0
    assert metrics["network"]["details"] == {
        "active_interface_count": 1, "interface_count": 2,
    }
    assert metrics["battery"]["details"]["plugged_in"] is True
    assert metrics["temperature"]["value"] == 52.0
    assert metrics["processes"]["value"] == 3
    serialized = str(snapshot)
    assert "en0" not in serialized
    assert "utun0" not in serialized
    assert "path" not in serialized.casefold()


def test_operational_snapshot_marks_unavailable_measurements_unknown() -> None:
    class RestrictedSystem(FakeSystem):
        @staticmethod
        def sensors_battery():
            raise PermissionError("denied")

        @staticmethod
        def sensors_temperatures():
            raise OSError("unsupported")

    snapshot = OperationalSnapshotCollector(
        "linux", system=RestrictedSystem(), clock=lambda: NOW
    ).collect().describe()
    metrics = {item["metric_id"]: item for item in snapshot["metrics"]}

    assert metrics["battery"] == {
        "metric_id": "battery", "status": "unknown", "value": None,
        "unit": "percent", "details": {},
    }
    assert metrics["temperature"]["status"] == "unknown"
    assert metrics["temperature"]["value"] is None
