import json
from pathlib import Path

import pytest

from Core.capability_maturity import CapabilityMaturity, CapabilityMaturityRegistry


def test_canonical_maturity_registry_is_valid_and_truthful() -> None:
    path = (
        Path(__file__).resolve().parent
        / "Knowledge" / "SystemDevelopment" / "capability_maturity.json"
    )
    registry = CapabilityMaturityRegistry.load(path)
    assert registry.get("dashboard.shell").maturity is CapabilityMaturity.INTEGRATED
    assert registry.get("dashboard.theme.additional-profiles").maturity is CapabilityMaturity.PLANNED
    assert registry.get("developer-alpha.end-to-end").maturity is CapabilityMaturity.INTEGRATED
    assert registry.get("agent.runtime").alpha_visible is False
    assert all("maturity" in item for item in registry.describe())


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
                        "maturity": "verified",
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
