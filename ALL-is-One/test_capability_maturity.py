import json
from pathlib import Path

import pytest

from Core.capability_maturity import (
    CapabilityEvidenceStatus,
    CapabilityMaturityRegistry,
    CapabilityReadiness,
)


def test_canonical_maturity_registry_is_valid_and_truthful() -> None:
    path = (
        Path(__file__).resolve().parent
        / "Knowledge" / "SystemDevelopment" / "capability_maturity.json"
    )
    registry = CapabilityMaturityRegistry.load(path)
    assert registry.get("dashboard.shell").readiness is CapabilityReadiness.INTEGRATED
    assert registry.get("dashboard.shell").evidence_status is CapabilityEvidenceStatus.INDEPENDENTLY_VERIFIED
    assert registry.get("dashboard.theme.additional-profiles").readiness is CapabilityReadiness.PLANNED
    assert registry.get("developer-alpha.end-to-end").readiness is CapabilityReadiness.INTEGRATED
    assert registry.get("agent.runtime").alpha_visible is False
    assert all("readiness" in item and "evidence_status" in item for item in registry.describe())


def test_non_planned_entry_requires_evidence(tmp_path: Path) -> None:
    path = tmp_path / "registry.json"
    path.write_text(
        json.dumps(
            {
                "schema": CapabilityMaturityRegistry.SCHEMA,
                "entries": [
                    {
                        "capability_id": "example",
                        "label": "Example",
                        "readiness": "operational",
                        "evidence_status": "independently_verified",
                        "evidence": [],
                        "alpha_visible": True,
                        "notes": "Evidence must not be omitted.",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="requires explicit evidence"):
        CapabilityMaturityRegistry.load(path)
