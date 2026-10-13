"""Local, evidence-based integrity checks for managed ALL-is-One resources."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from hashlib import sha256
import json
from pathlib import Path
import tempfile
from types import MappingProxyType
from typing import Iterable, Mapping


class IntegrityManifestError(RuntimeError):
    """Raised when a local integrity manifest cannot be used safely."""


class IntegrityTechnicalStatus(StrEnum):
    BASELINE_MATCH = "baseline_match"
    MODIFIED = "modified"
    MISSING = "missing"
    UNREADABLE = "unreadable"
    UNKNOWN = "unknown"
    CORRUPTED = "corrupted"


class IntegrityTrustStatus(StrEnum):
    """Origin quality of the evidence, separate from its technical result."""

    LOCAL = "local"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class IntegrityManifestEntry:
    path: str
    component: str
    sha256_digest: str

    def __post_init__(self) -> None:
        _validate_relative_path(self.path)
        if not self.component.strip():
            raise ValueError("An integrity manifest entry requires a component.")
        if len(self.sha256_digest) != 64 or any(character not in "0123456789abcdef" for character in self.sha256_digest):
            raise ValueError("An integrity manifest entry requires a lowercase SHA-256 digest.")


@dataclass(frozen=True, slots=True)
class IntegrityManifest:
    format: str
    version: int
    generated_at: datetime
    entries: tuple[IntegrityManifestEntry, ...]

    FORMAT = "all-is-one.local-integrity-manifest"
    VERSION = 1

    def __post_init__(self) -> None:
        if self.format != self.FORMAT or self.version != self.VERSION:
            raise ValueError("Unsupported integrity manifest format or version.")
        if self.generated_at.tzinfo is None:
            raise ValueError("Integrity manifest timestamps must be timezone-aware.")
        paths = tuple(entry.path for entry in self.entries)
        if len(paths) != len(set(paths)):
            raise ValueError("An integrity manifest cannot contain duplicate paths.")

    @classmethod
    def load(cls, path: str | Path) -> "IntegrityManifest":
        manifest_path = Path(path)
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except FileNotFoundError as error:
            raise IntegrityManifestError("The local integrity manifest is missing.") from error
        except (OSError, json.JSONDecodeError) as error:
            raise IntegrityManifestError("The local integrity manifest is unreadable or malformed.") from error
        try:
            entries = tuple(
                IntegrityManifestEntry(entry["path"], entry["component"], entry["sha256"])
                for entry in data["entries"]
            )
            return cls(
                data["format"],
                data["version"],
                datetime.fromisoformat(data["generated_at"]),
                entries,
            )
        except (KeyError, TypeError, ValueError) as error:
            raise IntegrityManifestError("The local integrity manifest has an invalid structure.") from error

    def as_json(self) -> str:
        return json.dumps(
            {
                "format": self.format,
                "version": self.version,
                "generated_at": self.generated_at.isoformat(),
                "entries": [
                    {"path": entry.path, "component": entry.component, "sha256": entry.sha256_digest}
                    for entry in self.entries
                ],
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        ) + "\n"


@dataclass(frozen=True, slots=True)
class IntegrityEvidence:
    component: str
    path: str
    technical_status: IntegrityTechnicalStatus
    reason: str
    expected_digest: str | None = None
    observed_digest: str | None = None
    modified_at: datetime | None = None


@dataclass(frozen=True, slots=True)
class IntegritySnapshot:
    observed_at: datetime
    technical_status: IntegrityTechnicalStatus
    trust_status: IntegrityTrustStatus
    reason: str
    manifest_version: int | None
    evidence: tuple[IntegrityEvidence, ...]

    def __post_init__(self) -> None:
        if self.observed_at.tzinfo is None:
            raise ValueError("Integrity observation times must be timezone-aware.")

    @property
    def issue_count(self) -> int:
        return sum(item.technical_status is not IntegrityTechnicalStatus.BASELINE_MATCH for item in self.evidence)

    def summary(self) -> Mapping[str, object]:
        return MappingProxyType(
            {
                "technical_status": self.technical_status.value,
                "trust_status": self.trust_status.value,
                "reason": self.reason,
                "manifest_version": self.manifest_version,
                "component_count": len(self.evidence),
                "issue_count": self.issue_count,
                "evidence": tuple(
                    MappingProxyType(
                        {
                            "component": item.component,
                            "path": item.path,
                            "technical_status": item.technical_status.value,
                            "reason": item.reason,
                            "expected_digest": item.expected_digest,
                            "observed_digest": item.observed_digest,
                            "modified_at": item.modified_at.isoformat() if item.modified_at is not None else None,
                        }
                    )
                    for item in self.evidence
                ),
            }
        )


class IntegrityService:
    """Check only explicitly managed ALL-is-One resources; never repair them."""

    _MANAGED_SCOPES: tuple[tuple[str, tuple[str, ...]], ...] = (
        ("ALL-is-One/Core", (".py",)),
        ("ALL-is-One/Engine", (".py",)),
        ("ALL-is-One/Platform", (".py", ".swift")),
        ("ALL-is-One/Skills", (".py",)),
        ("ALL-is-One/Interaction", (".py",)),
        ("ALL-is-One/Knowledge", (".py", ".json", ".md")),
        ("ALL-is-One/Aliz", (".py",)),
        ("ALL-is-One/Capabilities", (".py",)),
        ("ALL-is-One/Cognition", (".py",)),
        ("ALL-is-One/Language", (".py",)),
        ("ALL-is-One/Learning", (".py",)),
        ("ALL-is-One/Memory", (".py",)),
        ("ALL-is-One/Neural", (".py",)),
        ("ALL-is-One/Identity", (".py",)),
        ("ALL-is-One/Governance", (".py",)),
        ("ALL-is-One/Security", (".py",)),
        ("ALL-is-One/Presentation", (".py",)),
        ("ALL-is-One/Tasks", (".py",)),
    )
    _EXPLICIT_PATHS: tuple[tuple[str, str], ...] = (
        ("ALL-is-One/main.py", "runtime"),
        ("ALL-is-One/config/engine.example.json", "configuration"),
        ("requirements.txt", "runtime"),
        ("Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md", "constitution"),
    )

    def __init__(self, project_root: str | Path, manifest_path: str | Path | None = None) -> None:
        self._project_root = Path(project_root).resolve()
        self._manifest_path = Path(manifest_path or self._project_root / "integrity_manifest.json").resolve()

    @classmethod
    def default(cls) -> "IntegrityService":
        return cls(Path(__file__).resolve().parents[2])

    @property
    def manifest_path(self) -> Path:
        return self._manifest_path

    def inspect(self) -> IntegritySnapshot:
        observed_at = datetime.now(timezone.utc)
        if not self._manifest_path.is_file():
            return IntegritySnapshot(
                observed_at,
                IntegrityTechnicalStatus.UNKNOWN,
                IntegrityTrustStatus.UNKNOWN,
                "No local integrity manifest is configured for this runtime.",
                None,
                (),
            )
        try:
            manifest = IntegrityManifest.load(self._manifest_path)
        except IntegrityManifestError as error:
            return IntegritySnapshot(
                observed_at,
                IntegrityTechnicalStatus.CORRUPTED,
                IntegrityTrustStatus.UNKNOWN,
                str(error),
                None,
                (),
            )

        evidence = [self._inspect_entry(entry) for entry in manifest.entries]
        known_paths = {entry.path for entry in manifest.entries}
        evidence.extend(self._inspect_unknown_paths(known_paths))
        overall = _select_overall_status(evidence)
        return IntegritySnapshot(
            observed_at,
            overall,
            IntegrityTrustStatus.LOCAL,
            _overall_reason(overall),
            manifest.version,
            tuple(sorted(evidence, key=lambda item: item.path)),
        )

    def generate_local_manifest(self) -> IntegrityManifest:
        """Create a deliberate developer/release baseline; never called at runtime."""
        generated_at = datetime.now(timezone.utc)
        entries = tuple(
            IntegrityManifestEntry(path, component, _sha256_file(self._project_root / path))
            for path, component in self._managed_paths()
        )
        return IntegrityManifest(IntegrityManifest.FORMAT, IntegrityManifest.VERSION, generated_at, entries)

    def write_local_manifest(self) -> IntegrityManifest:
        """Atomically write an explicitly generated local baseline manifest."""
        manifest = self.generate_local_manifest()
        self._manifest_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=self._manifest_path.parent,
            prefix=f".{self._manifest_path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary:
            temporary.write(manifest.as_json())
            temporary_path = Path(temporary.name)
        temporary_path.replace(self._manifest_path)
        return manifest

    def _managed_paths(self) -> tuple[tuple[str, str], ...]:
        paths: list[tuple[str, str]] = []
        for scope, suffixes in self._MANAGED_SCOPES:
            scope_path = self._project_root / scope
            component = scope.removeprefix("ALL-is-One/").split("/", 1)[0].lower()
            for candidate in scope_path.rglob("*"):
                if candidate.is_file() and candidate.suffix in suffixes:
                    paths.append((candidate.relative_to(self._project_root).as_posix(), component))
        paths.extend(self._EXPLICIT_PATHS)
        return tuple(sorted(paths))

    def _inspect_entry(self, entry: IntegrityManifestEntry) -> IntegrityEvidence:
        candidate = self._project_root / entry.path
        try:
            metadata = candidate.stat()
        except FileNotFoundError:
            return IntegrityEvidence(
                entry.component,
                entry.path,
                IntegrityTechnicalStatus.MISSING,
                "The manifest-managed file is missing.",
                expected_digest=entry.sha256_digest,
            )
        except OSError:
            return IntegrityEvidence(
                entry.component,
                entry.path,
                IntegrityTechnicalStatus.UNREADABLE,
                "The manifest-managed file metadata cannot be read.",
                expected_digest=entry.sha256_digest,
            )
        try:
            observed_digest = _sha256_file(candidate)
        except OSError:
            return IntegrityEvidence(
                entry.component,
                entry.path,
                IntegrityTechnicalStatus.UNREADABLE,
                "The manifest-managed file content cannot be read.",
                expected_digest=entry.sha256_digest,
                modified_at=datetime.fromtimestamp(metadata.st_mtime, timezone.utc),
            )
        technical_status = (
            IntegrityTechnicalStatus.BASELINE_MATCH
            if observed_digest == entry.sha256_digest
            else IntegrityTechnicalStatus.MODIFIED
        )
        reason = (
            "The current SHA-256 matches the local manifest baseline."
            if technical_status is IntegrityTechnicalStatus.BASELINE_MATCH
            else "The current SHA-256 differs from the local manifest baseline."
        )
        return IntegrityEvidence(
            entry.component,
            entry.path,
            technical_status,
            reason,
            entry.sha256_digest,
            observed_digest,
            datetime.fromtimestamp(metadata.st_mtime, timezone.utc),
        )

    def _inspect_unknown_paths(self, known_paths: set[str]) -> Iterable[IntegrityEvidence]:
        for path, component in self._managed_paths():
            if path not in known_paths:
                candidate = self._project_root / path
                try:
                    modified_at = datetime.fromtimestamp(candidate.stat().st_mtime, timezone.utc)
                    observed_digest = _sha256_file(candidate)
                except OSError:
                    yield IntegrityEvidence(
                        component,
                        path,
                        IntegrityTechnicalStatus.UNREADABLE,
                        "A managed-scope file without a manifest entry cannot be read.",
                    )
                else:
                    yield IntegrityEvidence(
                        component,
                        path,
                        IntegrityTechnicalStatus.UNKNOWN,
                        "A relevant file exists in a managed scope but has no manifest entry.",
                        observed_digest=observed_digest,
                        modified_at=modified_at,
                    )


def _validate_relative_path(path: str) -> None:
    candidate = Path(path)
    if not path or candidate.is_absolute() or ".." in candidate.parts:
        raise ValueError("Integrity manifest paths must be non-empty project-relative paths.")


def _sha256_file(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def _select_overall_status(evidence: Iterable[IntegrityEvidence]) -> IntegrityTechnicalStatus:
    statuses = {item.technical_status for item in evidence}
    for status in (
        IntegrityTechnicalStatus.CORRUPTED,
        IntegrityTechnicalStatus.UNREADABLE,
        IntegrityTechnicalStatus.MISSING,
        IntegrityTechnicalStatus.UNKNOWN,
        IntegrityTechnicalStatus.MODIFIED,
    ):
        if status in statuses:
            return status
    return IntegrityTechnicalStatus.BASELINE_MATCH


def _overall_reason(status: IntegrityTechnicalStatus) -> str:
    reasons = {
        IntegrityTechnicalStatus.BASELINE_MATCH: "All manifest-managed resources match the local baseline.",
        IntegrityTechnicalStatus.MODIFIED: "One or more managed resources differ from the local baseline.",
        IntegrityTechnicalStatus.MISSING: "One or more manifest-managed resources are missing.",
        IntegrityTechnicalStatus.UNREADABLE: "One or more managed resources cannot be read.",
        IntegrityTechnicalStatus.UNKNOWN: "One or more relevant managed-scope resources are absent from the manifest.",
        IntegrityTechnicalStatus.CORRUPTED: "The local integrity manifest cannot be used safely.",
    }
    return reasons[status]
