from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from Core.capability_maturity import (
    CapabilityEvidenceStatus,
    CapabilityMaturityEntry,
    CapabilityMaturityRegistry,
    CapabilityReadiness,
)
from Core.capability_registry import Capability
from Core.core import Core
from Core.integration_catalog import IntegrationCatalog
from Core.operation_contract import OperationContractCatalog
from Core.operational_capability_readiness import (
    OperationalAvailability,
    OperationalCapabilityReadinessService,
)
from test_core import FakePlatform, _constitution, _engine_runtime


NOW = datetime(2026, 8, 13, 10, 0, tzinfo=timezone.utc)


def _maturity() -> CapabilityMaturityRegistry:
    return CapabilityMaturityRegistry(
        (
            CapabilityMaturityEntry(
                "dashboard.shell", "Dashboard Shell", CapabilityReadiness.INTEGRATED,
                CapabilityEvidenceStatus.INDEPENDENTLY_VERIFIED, ("dashboard-test",), True,
                "Bekötve, de személyes működési lezárásra vár.",
            ),
            CapabilityMaturityEntry(
                "macos.finder.reveal", "Mappa megmutatása a Finderben", CapabilityReadiness.OPERATIONAL,
                CapabilityEvidenceStatus.PERSONALLY_EXPERIENCED, ("UT-001",), True,
                "Személyesen megtapasztalt művelet.",
            ),
            CapabilityMaturityEntry(
                "agent.runtime", "Agent Runtime", CapabilityReadiness.PLANNED,
                CapabilityEvidenceStatus.DECLARED, (), False, "Későbbi fejlesztési terület.",
            ),
        )
    )


def _build():
    return OperationalCapabilityReadinessService().build(
        platform_snapshot={"system": "Darwin", "serial_number": "must-not-leak"},
        capabilities={
            "filesystem": Capability("filesystem", True, {"home_path": "/Users/private"}),
            "applications": Capability("applications", True, {"catalog": ("secret",)}),
            "window_management": Capability("window_management", False, {"process_trusted": False}),
        },
        skills=(),
        integrations=IntegrationCatalog.default_descriptors(),
        contracts=OperationContractCatalog.default_contracts(),
        maturity=_maturity(),
        generated_at=NOW,
    )


def test_readiness_separates_runtime_availability_approval_and_development_state() -> None:
    snapshot = _build()
    items = {item.capability_id: item for item in snapshot.items}
    assert items["runtime.filesystem"].availability is OperationalAvailability.AVAILABLE
    assert items["integration.macos.visual_use"].availability is OperationalAvailability.APPROVAL_REQUIRED
    assert items["integration.macos.visual_use"].requestable_now is True
    assert items["integration.macos.window_management"].availability is OperationalAvailability.OS_PERMISSION_REQUIRED
    assert items["integration.windows.visual_use"].availability is OperationalAvailability.UNSUPPORTED_ON_PLATFORM
    assert items["product.dashboard.shell"].availability is OperationalAvailability.CONFIGURATION_REQUIRED
    assert items["product.dashboard.shell"].requestable_now is False
    assert items["product.macos.finder.reveal"].evidence_status is CapabilityEvidenceStatus.PERSONALLY_EXPERIENCED
    assert items["product.agent.runtime"].availability is OperationalAvailability.PLANNED


def test_readiness_is_deterministic_and_payloadless() -> None:
    first = _build()
    second = _build()
    assert first.snapshot_id == second.snapshot_id
    assert first.describe() == second.describe()
    rendered = repr(dict(first.describe()))
    assert "/Users/private" not in rendered
    assert "serial_number" not in rendered
    assert "must-not-leak" not in rendered
    assert "secret" not in rendered


def test_core_exposes_readiness_only_while_ready() -> None:
    with TemporaryDirectory() as directory:
        core = Core(
            constitution_path=_constitution(Path(directory) / "constitution.md"),
            capability_maturity_registry=_maturity(),
        )
        core.start(_engine_runtime(FakePlatform()))
        snapshot = core.describe_operational_capability_readiness()
        assert snapshot["schema"] == "operational_capability_readiness.v1"
        assert snapshot["current_platform"] == "macOS"
        assert snapshot["authority"] == "read_only_no_execution_authority"
        core.stop()
        try:
            core.describe_operational_capability_readiness()
        except RuntimeError as error:
            assert "READY" in str(error)
        else:
            raise AssertionError("Stopped Core must not publish live operational readiness.")
