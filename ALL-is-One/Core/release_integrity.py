"""Release-only integrity manifest generation and freshness verification."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .integrity import IntegrityManifest, IntegrityManifestError, IntegrityService


@dataclass(frozen=True, slots=True)
class IntegrityManifestDifference:
    path: str
    reason: str


def compare_release_manifest(
    project_root: str | Path,
    manifest_path: str | Path | None = None,
) -> tuple[IntegrityManifestDifference, ...]:
    """Compare the checked-in baseline with canonical managed sources.

    The generated timestamp is deliberately ignored. Release content, component
    ownership and file membership must match exactly.
    """
    root = Path(project_root).resolve()
    path = Path(manifest_path or root / "integrity_manifest.json").resolve()
    service = IntegrityService(root, path)
    try:
        recorded = IntegrityManifest.load(path)
    except IntegrityManifestError as error:
        return (IntegrityManifestDifference(path.relative_to(root).as_posix(), str(error)),)
    expected = service.generate_local_manifest()
    recorded_entries = {entry.path: entry for entry in recorded.entries}
    expected_entries = {entry.path: entry for entry in expected.entries}
    differences: list[IntegrityManifestDifference] = []
    for candidate in sorted(recorded_entries.keys() - expected_entries.keys()):
        differences.append(IntegrityManifestDifference(candidate, "no longer belongs to the managed release set"))
    for candidate in sorted(expected_entries.keys() - recorded_entries.keys()):
        differences.append(IntegrityManifestDifference(candidate, "is missing from the release manifest"))
    for candidate in sorted(recorded_entries.keys() & expected_entries.keys()):
        actual = recorded_entries[candidate]
        wanted = expected_entries[candidate]
        if actual.component != wanted.component:
            differences.append(IntegrityManifestDifference(candidate, "has stale component ownership"))
        elif actual.sha256_digest != wanted.sha256_digest:
            differences.append(IntegrityManifestDifference(candidate, "has a stale SHA-256 digest"))
    return tuple(differences)


def assert_release_manifest_current(project_root: str | Path) -> None:
    differences = compare_release_manifest(project_root)
    if differences:
        summary = "; ".join(f"{item.path}: {item.reason}" for item in differences[:8])
        remaining = len(differences) - 8
        if remaining > 0:
            summary += f"; and {remaining} more"
        raise ValueError(
            "The release integrity manifest is stale. Run the explicit release "
            f"manifest generator before packaging. Differences: {summary}"
        )
