from dataclasses import replace
from datetime import datetime, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.reflection_engine import (
    ReflectionEngine,
    ReflectionIssueKind,
    ReflectionStatus,
)
from Core.response_composition import (
    ComposedResponse,
    ResponseCompositionService,
    ResponseSegmentKind,
)


NOW = datetime(2026, 8, 1, 19, 0, tzinfo=timezone.utc)


def statement(identifier: str = "statement-1") -> CognitionStatement:
    evidence = CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        "source-1",
        "test",
        0.9,
        NOW,
        evidence_id="evidence-1",
    )
    return CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"ready": True},
        (evidence,),
        0.9,
        {"subject_id": "system.core"},
        statement_id=identifier,
        created_at=NOW,
    )


def response_for(source: CognitionStatement) -> ComposedResponse:
    return ResponseCompositionService().compose((source,))


def test_verified_response_preserves_objects_and_creates_no_learning() -> None:
    source = statement()
    response = response_for(source)

    report = ReflectionEngine().inspect(response, statements=(source,))

    assert report.status is ReflectionStatus.VERIFIED
    assert report.issues == ()
    assert report.checked_statement_ids == (source.statement_id,)
    assert not report.changed_response
    assert not report.created_learning


def test_missing_source_requires_review() -> None:
    source = statement()
    report = ReflectionEngine().inspect(response_for(source), statements=())

    assert report.status is ReflectionStatus.REVIEW_REQUIRED
    assert report.issues[0].kind is ReflectionIssueKind.STATEMENT_MISSING


@pytest.mark.parametrize(
    ("field", "value", "issue"),
    (
        ("evidence_ids", ("other-evidence",), ReflectionIssueKind.EVIDENCE_MISMATCH),
        ("kind", ResponseSegmentKind.INFERENCE, ReflectionIssueKind.LABEL_MISMATCH),
        ("confidence", 0.5, ReflectionIssueKind.CONFIDENCE_MISMATCH),
    ),
)
def test_traceability_mismatch_requires_review(field, value, issue) -> None:
    source = statement()
    original = response_for(source)
    altered_segment = replace(original.segments[0], **{field: value})
    altered = replace(original, segments=(altered_segment,))

    report = ReflectionEngine().inspect(altered, statements=(source,))

    assert report.status is ReflectionStatus.REVIEW_REQUIRED
    assert issue in {item.kind for item in report.issues}


def test_diagnostic_hides_response_and_statement_payload() -> None:
    source = statement()
    response = response_for(source)
    report = ReflectionEngine().inspect(response, statements=(source,))
    diagnostic = dict(report.diagnostic())

    assert diagnostic["status"] == "verified"
    assert response.text not in repr(diagnostic)
    assert "ready" not in repr(diagnostic)


def test_duplicate_statement_ids_are_rejected() -> None:
    first = statement()
    second = statement()

    with pytest.raises(ValueError, match="identifiers must be unique"):
        ReflectionEngine().inspect(response_for(first), statements=(first, second))
