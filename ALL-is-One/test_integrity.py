from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.integrity import (
    IntegrityManifest,
    IntegrityManifestEntry,
    IntegrityService,
    IntegrityTechnicalStatus,
    IntegrityTrustStatus,
)


def _write(path: Path, content: str = "source\n") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _integrity_project(directory: str) -> tuple[Path, IntegrityService]:
    root = Path(directory)
    _write(root / "ALL-is-One/Core/module.py")
    _write(root / "ALL-is-One/Engine/engine.py")
    _write(root / "ALL-is-One/Platform/macOS/adapter.py")
    _write(root / "ALL-is-One/Platform/macOS/adapter.swift")
    _write(root / "ALL-is-One/Skills/skill.py")
    _write(root / "ALL-is-One/main.py")
    _write(root / "ALL-is-One/config/engine.example.json", "{}\n")
    _write(root / "requirements.txt", "cryptography\n")
    _write(root / "Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md", "# Constitution\n")
    service = IntegrityService(root)
    service.write_local_manifest()
    return root, service


def test_integrity_service_reports_local_baseline_with_evidence() -> None:
    with TemporaryDirectory() as directory:
        _root, service = _integrity_project(directory)

        snapshot = service.inspect()

        assert snapshot.technical_status is IntegrityTechnicalStatus.BASELINE_MATCH
        assert snapshot.trust_status is IntegrityTrustStatus.LOCAL
        assert snapshot.issue_count == 0
        assert snapshot.evidence
        assert all(item.expected_digest == item.observed_digest for item in snapshot.evidence)
        assert all(item.modified_at is not None for item in snapshot.evidence)


def test_integrity_detects_new_aliz_runtime_code_and_subsequent_changes(tmp_path: Path) -> None:
    root, service = _integrity_project(str(tmp_path))
    paths = [
        f"ALL-is-One/{domain}/module.py"
        for domain in ("Aliz", "Language", "Cognition", "Knowledge/Language", "Knowledge/Concepts",
                       "Memory", "Learning", "Neural", "Capabilities/ExternalRuntime")
    ]
    for path in paths:
        _write(root / path)
    evidence = {item.path: item for item in service.inspect().evidence}
    assert all(evidence[path].technical_status is IntegrityTechnicalStatus.UNKNOWN for path in paths)
    service.write_local_manifest()
    for path in paths:
        _write(root / path, "changed\n")
    evidence = {item.path: item for item in service.inspect().evidence}
    assert all(evidence[path].technical_status is IntegrityTechnicalStatus.MODIFIED for path in paths)


def test_integrity_service_reports_a_missing_manifest_as_unknown_not_trusted() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        snapshot = IntegrityService(root).inspect()

        assert snapshot.technical_status is IntegrityTechnicalStatus.UNKNOWN
        assert snapshot.trust_status is IntegrityTrustStatus.UNKNOWN
        assert snapshot.evidence == ()


def test_integrity_service_explains_modified_missing_and_unknown_resources() -> None:
    with TemporaryDirectory() as directory:
        root, service = _integrity_project(directory)
        _write(root / "ALL-is-One/Core/module.py", "modified\n")
        (root / "ALL-is-One/Engine/engine.py").unlink()
        _write(root / "ALL-is-One/Skills/unknown.py", "unknown\n")

        snapshot = service.inspect()
        by_path = {item.path: item for item in snapshot.evidence}

        assert snapshot.technical_status is IntegrityTechnicalStatus.MISSING
        assert by_path["ALL-is-One/Core/module.py"].technical_status is IntegrityTechnicalStatus.MODIFIED
        assert by_path["ALL-is-One/Core/module.py"].expected_digest != by_path["ALL-is-One/Core/module.py"].observed_digest
        assert by_path["ALL-is-One/Engine/engine.py"].technical_status is IntegrityTechnicalStatus.MISSING
        assert by_path["ALL-is-One/Skills/unknown.py"].technical_status is IntegrityTechnicalStatus.UNKNOWN


def test_integrity_service_reports_unreadable_and_corrupted_manifest_states() -> None:
    with TemporaryDirectory() as directory:
        root, service = _integrity_project(directory)
        unreadable = root / "ALL-is-One/Core/unreadable.py"
        unreadable.mkdir()
        manifest = IntegrityManifest(
            IntegrityManifest.FORMAT,
            IntegrityManifest.VERSION,
            service.generate_local_manifest().generated_at,
            (IntegrityManifestEntry("ALL-is-One/Core/unreadable.py", "core", "0" * 64),),
        )
        service.manifest_path.write_text(manifest.as_json(), encoding="utf-8")

        unreadable_snapshot = service.inspect()

        assert unreadable_snapshot.technical_status is IntegrityTechnicalStatus.UNREADABLE
        unreadable_evidence = next(
            item for item in unreadable_snapshot.evidence if item.path == "ALL-is-One/Core/unreadable.py"
        )
        assert unreadable_evidence.reason == "The manifest-managed file content cannot be read."
        service.manifest_path.write_text("not json", encoding="utf-8")

        corrupted_snapshot = service.inspect()

        assert corrupted_snapshot.technical_status is IntegrityTechnicalStatus.CORRUPTED
        assert corrupted_snapshot.trust_status is IntegrityTrustStatus.UNKNOWN
        assert corrupted_snapshot.evidence == ()
