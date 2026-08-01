from datetime import datetime, timezone

import pytest

from Core.origin_attribution import (
    AIOrigin,
    CognitionOriginKind,
    HumanOrigin,
    OriginProfile,
    StatementOriginAttribution,
    SystemOrigin,
)


NOW = datetime(2026, 8, 1, 21, 0, tzinfo=timezone.utc)


def test_origin_kinds_remain_distinct() -> None:
    profile = OriginProfile(
        (
            StatementOriginAttribution("human-1", HumanOrigin("owner-1"), NOW),
            StatementOriginAttribution("ai-1", AIOrigin("openai", "model", "v1"), NOW),
            StatementOriginAttribution("system-1", SystemOrigin("core", "1.0"), NOW),
        )
    )

    assert profile.kinds == (
        CognitionOriginKind.AI,
        CognitionOriginKind.HUMAN,
        CognitionOriginKind.SYSTEM,
    )
    assert profile.contains_ai
    assert profile.has_independent_non_ai_origin


def test_ai_origin_requires_model_provenance() -> None:
    with pytest.raises(ValueError, match="provider, model and model version"):
        AIOrigin("openai", "model", "")


def test_profile_rejects_multiple_origins_for_same_statement() -> None:
    with pytest.raises(ValueError, match="one attribution per statement"):
        OriginProfile(
            (
                StatementOriginAttribution("same", HumanOrigin("owner-1"), NOW),
                StatementOriginAttribution("same", SystemOrigin("core", "1.0"), NOW),
            )
        )


def test_diagnostic_exposes_provenance_but_not_payload() -> None:
    attribution = StatementOriginAttribution(
        "ai-1", AIOrigin("openai", "model", "v1"), NOW
    )
    diagnostic = dict(attribution.diagnostic())
    assert diagnostic["origin_kind"] == "ai"
    assert diagnostic["provider_id"] == "openai"
    assert "payload" not in diagnostic
