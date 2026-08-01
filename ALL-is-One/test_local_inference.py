from datetime import datetime, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.local_inference import (
    InferenceCondition,
    InferenceConclusion,
    InferenceStatus,
    LocalInferenceEngine,
    LocalInferenceRule,
    LocalInferenceRuleCatalog,
)
from Core.semantic_state import SemanticStateService


NOW = datetime(2026, 8, 1, 14, 0, tzinfo=timezone.utc)


def sourced(subject: str, predicate: str, value, identifier: str, confidence: float = 1.0):
    reference = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        identifier,
        "test",
        confidence,
        NOW,
    )
    statement = CognitionEvidenceService()._sourced(
        CognitionStatementKind.CONTEXT_ASSERTION,
        {predicate: value},
        reference,
    )
    return SemanticStateService().build(subject=subject, statements=(statement,), now=NOW)


def rule(*conditions: InferenceCondition, confidence_cap: float = 0.9) -> LocalInferenceRule:
    return LocalInferenceRule(
        "system.ready.from_core_and_integrity",
        "1.0.0",
        conditions,
        InferenceConclusion("all-is-one", "readiness", "ready"),
        confidence_cap,
    )


def engine(active_rule: LocalInferenceRule) -> LocalInferenceEngine:
    return LocalInferenceEngine(LocalInferenceRuleCatalog((active_rule,)))


def test_exact_versioned_rule_produces_derived_statement() -> None:
    active_rule = rule(
        InferenceCondition("core", "state", "ready"),
        InferenceCondition("integrity", "status", "baseline_match"),
        confidence_cap=0.85,
    )
    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version="1.0.0",
        snapshots={
            "core": sourced("core", "state", "ready", "core-state", 0.95),
            "integrity": sourced("integrity", "status", "baseline_match", "integrity-state", 0.9),
        },
    )

    assert result.status is InferenceStatus.PRODUCED
    assert result.statement is not None
    assert result.statement.kind is CognitionStatementKind.INFERENCE
    assert result.statement.truth_status is CognitionTruthStatus.DERIVED
    assert result.statement.confidence == 0.85
    assert result.statement.payload["readiness"] == "ready"
    assert result.statement.metadata == {
        "conclusion_subject_id": "all-is-one",
        "rule_id": active_rule.rule_id,
        "rule_version": "1.0.0",
    }
    assert not result.statement.is_canonical


def test_rule_requires_exact_registered_version() -> None:
    active_rule = rule(InferenceCondition("core", "state", "ready"))
    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version="2.0.0",
        snapshots={},
    )

    assert result.status is InferenceStatus.RULE_NOT_FOUND
    assert result.statement is None


def test_missing_input_stops_inference() -> None:
    active_rule = rule(InferenceCondition("core", "state", "ready"))
    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version=active_rule.version,
        snapshots={},
    )

    assert result.status is InferenceStatus.INPUT_MISSING


def test_conflicted_input_stops_inference() -> None:
    service = CognitionEvidenceService()
    first = service._sourced(
        CognitionStatementKind.CONTEXT_ASSERTION,
        {"state": "ready"},
        CognitionEvidenceReference(CognitionSourceKind.VERIFIED_CONTEXT, "one", "test", 1.0, NOW),
    )
    second = service._sourced(
        CognitionStatementKind.CONTEXT_ASSERTION,
        {"state": "stopped"},
        CognitionEvidenceReference(CognitionSourceKind.VERIFIED_CONTEXT, "two", "test", 1.0, NOW),
    )
    snapshot = SemanticStateService().build(subject="core", statements=(first, second), now=NOW)
    active_rule = rule(InferenceCondition("core", "state", "ready"))

    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version=active_rule.version,
        snapshots={"core": snapshot},
    )

    assert result.status is InferenceStatus.INPUT_CONFLICTED


def test_provider_only_input_stops_inference() -> None:
    reference = CognitionEvidenceReference(
        CognitionSourceKind.PROVIDER_OUTPUT,
        "response-1",
        "provider:model",
        0.9,
        NOW,
    )
    statement = CognitionEvidenceService().derive(
        kind=CognitionStatementKind.PROVIDER_SUGGESTION,
        payload={"state": "ready"},
        evidence=(reference,),
        confidence=0.8,
    )
    snapshot = SemanticStateService().build(subject="core", statements=(statement,), now=NOW)
    active_rule = rule(InferenceCondition("core", "state", "ready"))

    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version=active_rule.version,
        snapshots={"core": snapshot},
    )

    assert result.status is InferenceStatus.INPUT_NOT_SOURCED


def test_condition_mismatch_is_not_an_inference() -> None:
    active_rule = rule(InferenceCondition("core", "state", "ready"))
    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version=active_rule.version,
        snapshots={"core": sourced("core", "state", "stopped", "core-state")},
    )

    assert result.status is InferenceStatus.CONDITION_NOT_MET


def test_scalar_comparison_is_type_strict() -> None:
    active_rule = rule(InferenceCondition("setting", "value", 1))
    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version=active_rule.version,
        snapshots={"setting": sourced("setting", "value", True, "setting-value")},
    )

    assert result.status is InferenceStatus.CONDITION_NOT_MET


def test_duplicate_rule_version_is_rejected() -> None:
    active_rule = rule(InferenceCondition("core", "state", "ready"))
    catalog = LocalInferenceRuleCatalog((active_rule,))

    with pytest.raises(ValueError, match="already registered"):
        catalog.register(active_rule)


def test_rule_catalog_description_has_no_condition_values() -> None:
    active_rule = rule(InferenceCondition("core", "secret", "private-value"))
    description = LocalInferenceRuleCatalog((active_rule,)).describe()

    assert description[0]["condition_count"] == 1
    assert "private-value" not in repr(description)


def test_inference_result_diagnostic_has_no_statement_payload() -> None:
    active_rule = rule(InferenceCondition("core", "state", "ready"))
    result = engine(active_rule).evaluate(
        rule_id=active_rule.rule_id,
        version=active_rule.version,
        snapshots={"core": sourced("core", "state", "ready", "core-state")},
    )

    assert result.produced
    assert "readiness" not in repr(dict(result.diagnostic()))
