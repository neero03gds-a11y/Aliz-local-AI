from datetime import datetime, timezone

import pytest

from Core.cognition_evidence import (
    CognitionEvidenceReference,
    CognitionEvidenceService,
    CognitionSourceKind,
    CognitionStatement,
    CognitionStatementKind,
    CognitionTruthStatus,
)
from Core.response_composition import (
    ResponseCompositionService,
    ResponseLanguage,
    ResponseLanguageProfile,
    ResponseSegmentKind,
)


NOW = datetime(2026, 8, 1, 18, 0, tzinfo=timezone.utc)


def evidence(identifier: str = "evidence-1", confidence: float = 0.9):
    return CognitionEvidenceReference(
        CognitionSourceKind.VERIFIED_CONTEXT,
        identifier,
        "test",
        confidence,
        NOW,
    )


def statement(kind: CognitionStatementKind, value=True):
    reference = evidence()
    truth_status = {
        CognitionStatementKind.OBSERVATION: CognitionTruthStatus.SOURCED,
        CognitionStatementKind.INFERENCE: CognitionTruthStatus.DERIVED,
        CognitionStatementKind.PROVIDER_SUGGESTION: CognitionTruthStatus.UNTRUSTED,
        CognitionStatementKind.LEARNING_PROPOSAL: CognitionTruthStatus.PROPOSED,
    }[kind]
    return CognitionStatement(
        kind,
        truth_status,
        {"ready": value},
        (reference,),
        0.8,
        {"subject_id": "system.core"},
    )


def test_hungarian_is_default_and_requires_no_provider() -> None:
    response = ResponseCompositionService().compose(
        (statement(CognitionStatementKind.OBSERVATION),)
    )

    assert response.profile.language is ResponseLanguage.HUNGARIAN
    assert response.text == "Ellenőrzött tény — system.core: ready = igen."
    assert response.segments[0].kind is ResponseSegmentKind.FACT
    assert not response.used_provider
    assert not response.is_canonical


def test_english_profile_renders_same_language_neutral_segment() -> None:
    source = statement(CognitionStatementKind.INFERENCE, False)
    service = ResponseCompositionService()

    hu = service.compose((source,))
    en = service.compose(
        (source,), profile=ResponseLanguageProfile(language=ResponseLanguage.ENGLISH)
    )

    assert hu.segments == en.segments
    assert hu.text.startswith("Következtetés")
    assert en.text == "Inference — system.core: ready = no."


@pytest.mark.parametrize(
    ("kind", "segment_kind", "prefix"),
    (
        (CognitionStatementKind.OBSERVATION, ResponseSegmentKind.FACT, "Ellenőrzött tény"),
        (CognitionStatementKind.INFERENCE, ResponseSegmentKind.INFERENCE, "Következtetés"),
        (CognitionStatementKind.PROVIDER_SUGGESTION, ResponseSegmentKind.UNCERTAINTY, "Nem ellenőrzött állítás"),
        (CognitionStatementKind.LEARNING_PROPOSAL, ResponseSegmentKind.SUGGESTION, "Javaslat"),
    ),
)
def test_truth_status_is_visibly_preserved(kind, segment_kind, prefix) -> None:
    response = ResponseCompositionService().compose((statement(kind),))

    assert response.segments[0].kind is segment_kind
    assert response.text.startswith(prefix)


def test_composition_requires_explicit_subject() -> None:
    source = CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"ready": True},
        (evidence(),),
        0.8,
    )

    with pytest.raises(ValueError, match="explicit subject id"):
        ResponseCompositionService().compose((source,))

    response = ResponseCompositionService().compose(
        (source,), subject_ids={source.statement_id: "system.core"}
    )
    assert response.segments[0].subject_id == "system.core"


def test_first_contract_rejects_multi_field_and_structured_payloads() -> None:
    multi = CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"ready": True, "mode": "local"},
        (evidence(),),
        0.8,
        {"subject_id": "system.core"},
    )
    structured = CognitionStatement(
        CognitionStatementKind.OBSERVATION,
        CognitionTruthStatus.SOURCED,
        {"state": {"ready": True}},
        (evidence("evidence-2"),),
        0.8,
        {"subject_id": "system.core"},
    )

    with pytest.raises(ValueError, match="one labelled payload field"):
        ResponseCompositionService().compose((multi,))
    with pytest.raises(ValueError, match="scalar payload"):
        ResponseCompositionService().compose((structured,))


def test_diagnostic_hides_response_text_and_values() -> None:
    response = ResponseCompositionService().compose(
        (statement(CognitionStatementKind.OBSERVATION, "private-value"),)
    )
    diagnostic = dict(response.diagnostic())

    assert diagnostic["segment_kinds"] == ("fact",)
    assert diagnostic["used_provider"] is False
    assert "private-value" not in repr(diagnostic)
    assert response.text not in repr(diagnostic)


def test_empty_input_is_rejected() -> None:
    with pytest.raises(ValueError, match="at least one cognition statement"):
        ResponseCompositionService().compose(())
