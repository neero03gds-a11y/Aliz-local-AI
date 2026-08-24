from datetime import datetime, timezone

import pytest

from Core.cognitive_integration import (
    CognitiveIntegrationService,
    IntegrationReference,
    IntegrationReferenceKind,
)


NOW = datetime(2026, 8, 20, 13, 0, tzinfo=timezone.utc)


def reference(kind: IntegrationReferenceKind, identifier: str, contradicted=()) -> IntegrationReference:
    return IntegrationReference(kind, identifier, (f"e-{identifier}",), 0.8, 0.9, contradicted)


def test_integration_preserves_kinds_and_contradictions_without_deciding() -> None:
    snapshot = CognitiveIntegrationService().integrate(
        "integration-1",
        (reference(IntegrationReferenceKind.GOAL, "g"), reference(IntegrationReferenceKind.VALUE, "v", ("other",))),
        created_at=NOW,
    )
    diagnostic = snapshot.diagnostic()
    assert diagnostic["contradiction_count"] == 1
    assert diagnostic["is_decision"] is False
    assert diagnostic["execution_enabled"] is False


def test_integration_rejects_duplicate_kind_reference_and_empty_input() -> None:
    item = reference(IntegrationReferenceKind.PERCEPT, "p")
    with pytest.raises(ValueError, match="unique per kind"):
        CognitiveIntegrationService().integrate("i", (item, item), created_at=NOW)
    with pytest.raises(ValueError, match="1 to 128"):
        CognitiveIntegrationService().integrate("i", (), created_at=NOW)


def test_integration_requires_timezone_aware_time() -> None:
    with pytest.raises(ValueError, match="timezone-aware"):
        CognitiveIntegrationService().integrate("i", (reference(IntegrationReferenceKind.PERCEPT, "p"),), created_at=datetime(2026, 8, 20))
