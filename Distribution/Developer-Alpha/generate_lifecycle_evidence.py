"""Create build-bound Alpha lifecycle evidence from exact JUnit results."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree


PROJECT_ROOT = Path(__file__).resolve().parents[2]
APPLICATION_ROOT = PROJECT_ROOT / "ALL-is-One"
sys.path.insert(0, str(APPLICATION_ROOT))

from Development.Alpha.lifecycle_evidence import AlphaLifecycleEvidenceCodec  # noqa: E402


REQUIRED_TESTS = {
    "graceful_shutdown": "test_supervisor_publishes_final_state_and_writes_private_runtime_files",
    "explicit_restart": "test_engine_restarts_only_when_explicitly_requested",
    "failure_state_published": "test_supervisor_reports_child_failure_without_retry_loop",
    "startup_rollback": "test_engine_rolls_back_and_enters_failed_state",
}


def build_identity(project_root: Path) -> str:
    recipe = project_root / "Distribution" / "Developer-Alpha" / "macOS"
    version = (recipe / "VERSION").read_text(encoding="utf-8").strip()
    integrity = project_root / "integrity_manifest.json"
    digest = hashlib.sha256(integrity.read_bytes()).hexdigest()
    return f"{version}+integrity.{digest[:16]}"


def generate(
    junit_xml: Path,
    output: Path,
    *,
    project_root: Path = PROJECT_ROOT,
    source_revision: str,
    generated_at: datetime | None = None,
) -> Path:
    revision = source_revision.strip()
    if not revision or len(revision) > 256:
        raise ValueError("A bounded source revision is required.")
    try:
        root = ElementTree.parse(junit_xml).getroot()
    except (OSError, ElementTree.ParseError) as error:
        raise ValueError("Lifecycle JUnit evidence is unreadable.") from error

    cases: dict[str, list[ElementTree.Element]] = {}
    for case in root.iter("testcase"):
        name = case.get("name")
        if name in REQUIRED_TESTS.values():
            cases.setdefault(name, []).append(case)

    evidence_ids: dict[str, str] = {}
    for check, test_name in REQUIRED_TESTS.items():
        matches = cases.get(test_name, [])
        if len(matches) != 1:
            raise ValueError(f"Lifecycle test must appear exactly once: {test_name}")
        case = matches[0]
        if any(case.find(status) is not None for status in ("failure", "error", "skipped")):
            raise ValueError(f"Lifecycle test did not pass: {test_name}")
        classname = case.get("classname", "").strip()
        if not classname:
            raise ValueError(f"Lifecycle test has no bounded origin: {test_name}")
        evidence_ids[check] = f"pytest-junit:{classname}::{test_name}"

    artifact = AlphaLifecycleEvidenceCodec.create(
        build_identity=build_identity(project_root.resolve()),
        source_revision=revision,
        generated_at=generated_at or datetime.now(timezone.utc),
        evidence_ids=evidence_ids,
    )
    AlphaLifecycleEvidenceCodec.write(output, artifact)
    return output.resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--junit-xml", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--source-revision", required=True)
    arguments = parser.parse_args()
    print(
        generate(
            arguments.junit_xml,
            arguments.output,
            project_root=arguments.project_root,
            source_revision=arguments.source_revision,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
