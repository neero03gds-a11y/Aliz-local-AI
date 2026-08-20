from __future__ import annotations

import hashlib
import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from Development.Alpha.lifecycle_evidence import AlphaLifecycleEvidenceCodec, REQUIRED_CHECKS


NOW = datetime(2026, 8, 20, 18, 0, tzinfo=timezone.utc)


def _module(project: Path):
    path = project / "Distribution" / "Developer-Alpha" / "generate_lifecycle_evidence.py"
    spec = importlib.util.spec_from_file_location("alpha_lifecycle_generator", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _project(tmp_path: Path) -> Path:
    project = tmp_path / "project"
    recipe = project / "Distribution" / "Developer-Alpha" / "macOS"
    recipe.mkdir(parents=True)
    (recipe / "VERSION").write_text("0.9.0\n", encoding="utf-8")
    (project / "integrity_manifest.json").write_text('{"files": []}\n', encoding="utf-8")
    return project


def _junit(path: Path, names: dict[str, str], *, bad: str | None = None, duplicate: bool = False) -> None:
    cases = []
    for name in names.values():
        child = '<failure message="failed" />' if name == bad else ""
        cases.append(f'<testcase classname="verified.lifecycle" name="{name}">{child}</testcase>')
    if duplicate:
        name = next(iter(names.values()))
        cases.append(f'<testcase classname="verified.lifecycle" name="{name}" />')
    path.write_text(f'<testsuite>{"".join(cases)}</testsuite>', encoding="utf-8")


def test_generator_accepts_only_the_exact_successful_junit_set(tmp_path: Path) -> None:
    canonical = Path(__file__).resolve().parents[1]
    generator = _module(canonical)
    project = _project(tmp_path)
    junit = tmp_path / "results.xml"
    output = tmp_path / "lifecycle.json"
    _junit(junit, generator.REQUIRED_TESTS)

    generator.generate(
        junit,
        output,
        project_root=project,
        source_revision="commit-123",
        generated_at=NOW,
    )

    digest = hashlib.sha256((project / "integrity_manifest.json").read_bytes()).hexdigest()
    artifact = AlphaLifecycleEvidenceCodec.load(
        output,
        expected_build_identity=f"0.9.0+integrity.{digest[:16]}",
        expected_source_revision="commit-123",
    )
    assert artifact.verified_snapshot() == {check: True for check in REQUIRED_CHECKS}
    assert "command" not in json.dumps(artifact.describe()).casefold()


@pytest.mark.parametrize("mode", ("missing", "failed", "duplicate"))
def test_generator_rejects_incomplete_failed_or_duplicate_results(tmp_path: Path, mode: str) -> None:
    canonical = Path(__file__).resolve().parents[1]
    generator = _module(canonical)
    project = _project(tmp_path)
    junit = tmp_path / "results.xml"
    names = dict(generator.REQUIRED_TESTS)
    bad = None
    duplicate = False
    if mode == "missing":
        names.pop(next(iter(names)))
    elif mode == "failed":
        bad = next(iter(names.values()))
    else:
        duplicate = True
    _junit(junit, names, bad=bad, duplicate=duplicate)

    with pytest.raises(ValueError):
        generator.generate(
            junit,
            tmp_path / "lifecycle.json",
            project_root=project,
            source_revision="commit-123",
            generated_at=NOW,
        )
