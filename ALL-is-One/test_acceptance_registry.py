import json
from pathlib import Path

import pytest

from Core.acceptance_registry import AcceptanceDecision, AcceptanceRegistry


APPLICATION_ROOT = Path(__file__).resolve().parent
ACCEPTANCE_ROOT = APPLICATION_ROOT / "Knowledge" / "SystemDevelopment" / "Acceptance"


def _record(record_id: str = "acceptance-test-1") -> dict[str, object]:
    return {
        "schema": "all-is-one.acceptance-record.v1",
        "record_id": record_id,
        "record_state": "canonical",
        "capability_id": "test.capability",
        "decision": "accepted",
        "decision_authority": {
            "kind": "authenticated_owner",
            "identity_reference": "owner:test",
            "authentication_evidence_reference": "evidence:test",
        },
        "tested_at": "2026-08-08T12:00:00+00:00",
        "scope": {
            "platform": "macos",
            "build_id": "test-build",
            "source_revision": "test-revision",
            "theme": None,
            "configuration_reference": None,
        },
        "experience": {
            "functionality": "passed",
            "appearance": "not_applicable",
            "usability": "passed",
            "accessibility": "not_tested",
            "safety": "passed",
            "performance": "passed",
            "communication": "not_applicable",
            "expectation_match": "passed",
        },
        "technical_evidence": ["test:evidence"],
        "observation_summary": "A tulajdonos a várt eredményt tapasztalta.",
        "limitations": [],
        "supersedes": [],
    }


def test_canonical_acceptance_registry_starts_truthfully_empty() -> None:
    snapshot = AcceptanceRegistry.load(ACCEPTANCE_ROOT / "acceptance_registry.json").snapshot()

    assert snapshot.records == ()
    assert dict(snapshot.current) == {}
    assert snapshot.decision_counts()[AcceptanceDecision.ACCEPTED.value] == 0


def test_registry_accepts_only_explicit_owner_canonical_record(tmp_path: Path) -> None:
    records = tmp_path / "records"
    records.mkdir()
    (records / "accepted.json").write_text(json.dumps(_record()), encoding="utf-8")
    (tmp_path / "acceptance_registry.json").write_text(
        json.dumps({"schema": "all-is-one.acceptance-registry.v1", "records": ["records/accepted.json"]}),
        encoding="utf-8",
    )

    snapshot = AcceptanceRegistry.load(tmp_path / "acceptance_registry.json").snapshot()

    current = next(iter(snapshot.current.values()))
    assert current.decision is AcceptanceDecision.ACCEPTED
    assert current.scope_key == (
        "test.capability", "macos", "test-build", "test-revision", None, None
    )


def test_platforms_keep_independent_current_acceptance(tmp_path: Path) -> None:
    records = tmp_path / "records"
    records.mkdir()
    macos = _record("acceptance-macos")
    windows = _record("acceptance-windows")
    windows["scope"]["platform"] = "windows"
    (records / "macos.json").write_text(json.dumps(macos), encoding="utf-8")
    (records / "windows.json").write_text(json.dumps(windows), encoding="utf-8")
    (tmp_path / "acceptance_registry.json").write_text(
        json.dumps(
            {
                "schema": "all-is-one.acceptance-registry.v1",
                "records": ["records/macos.json", "records/windows.json"],
            }
        ),
        encoding="utf-8",
    )

    snapshot = AcceptanceRegistry.load(tmp_path / "acceptance_registry.json").snapshot()

    assert len(snapshot.current) == 2


def test_same_scope_requires_explicit_supersession(tmp_path: Path) -> None:
    records = tmp_path / "records"
    records.mkdir()
    first = _record("acceptance-first")
    second = _record("acceptance-second")
    (records / "first.json").write_text(json.dumps(first), encoding="utf-8")
    (records / "second.json").write_text(json.dumps(second), encoding="utf-8")
    (tmp_path / "acceptance_registry.json").write_text(
        json.dumps(
            {
                "schema": "all-is-one.acceptance-registry.v1",
                "records": ["records/first.json", "records/second.json"],
            }
        ),
        encoding="utf-8",
    )

    registry = AcceptanceRegistry.load(tmp_path / "acceptance_registry.json")
    with pytest.raises(ValueError, match="explicit supersession"):
        registry.snapshot()


@pytest.mark.parametrize("record_state,authority", [("draft", "authenticated_owner"), ("canonical", "system")])
def test_registry_rejects_draft_or_system_generated_personal_decision(
    tmp_path: Path, record_state: str, authority: str
) -> None:
    records = tmp_path / "records"
    records.mkdir()
    payload = _record()
    payload["record_state"] = record_state
    payload["decision_authority"]["kind"] = authority
    (records / "invalid.json").write_text(json.dumps(payload), encoding="utf-8")
    (tmp_path / "acceptance_registry.json").write_text(
        json.dumps({"schema": "all-is-one.acceptance-registry.v1", "records": ["records/invalid.json"]}),
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        AcceptanceRegistry.load(tmp_path / "acceptance_registry.json")
