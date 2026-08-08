"""Owner-authorized, append-only acceptance evidence registry."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
import hashlib
import json
from pathlib import Path
from types import MappingProxyType
from typing import Mapping


class AcceptanceDecision(str, Enum):
    ACCEPTED = "accepted"
    CONDITIONALLY_ACCEPTED = "conditionally_accepted"
    REJECTED = "rejected"
    NOT_TESTED = "not_tested"
    EVIDENCE_CONFLICT = "evidence_conflict"
    RETEST_REQUIRED = "retest_required"
    SUPERSEDED = "superseded"
    REVOKED = "revoked"


@dataclass(frozen=True, slots=True)
class AcceptanceRecord:
    record_id: str
    capability_id: str
    decision: AcceptanceDecision
    platform: str
    build_id: str
    source_revision: str
    theme: str | None
    configuration_reference: str | None
    tested_at: datetime
    record_path: str
    supersedes: tuple[str, ...]

    @property
    def scope_key(self) -> tuple[str, str, str, str, str | None, str | None]:
        return (
            self.capability_id,
            self.platform,
            self.build_id,
            self.source_revision,
            self.theme,
            self.configuration_reference,
        )


@dataclass(frozen=True, slots=True)
class AcceptanceRegistrySnapshot:
    schema: str
    snapshot_id: str
    records: tuple[AcceptanceRecord, ...]
    current: Mapping[tuple[str, str, str, str, str | None, str | None], AcceptanceRecord]

    def decision_counts(self) -> Mapping[str, int]:
        counts = {decision.value: 0 for decision in AcceptanceDecision}
        for record in self.current.values():
            counts[record.decision.value] += 1
        return MappingProxyType(counts)


class AcceptanceRegistry:
    """Load canonical decisions without accepting drafts or private payloads."""

    SCHEMA = "all-is-one.acceptance-registry.v1"
    RECORD_SCHEMA = "all-is-one.acceptance-record.v1"
    REQUIRED_DIMENSIONS = frozenset(
        {
            "functionality",
            "appearance",
            "usability",
            "accessibility",
            "safety",
            "performance",
            "communication",
            "expectation_match",
        }
    )

    def __init__(self, registry_path: Path, records: tuple[AcceptanceRecord, ...]) -> None:
        self._registry_path = registry_path
        self._records = records

    @classmethod
    def load(cls, registry_path: str | Path) -> "AcceptanceRegistry":
        path = Path(registry_path).resolve()
        payload = json.loads(path.read_text("utf-8"))
        if payload.get("schema") != cls.SCHEMA:
            raise ValueError("Unsupported acceptance registry schema.")
        record_paths = payload.get("records")
        if not isinstance(record_paths, list):
            raise ValueError("Acceptance registry records must be an explicit list.")
        records: list[AcceptanceRecord] = []
        record_ids: set[str] = set()
        for item in record_paths:
            relative = Path(str(item))
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError("Acceptance records must use bounded relative paths.")
            record_path = (path.parent / relative).resolve()
            if path.parent not in record_path.parents:
                raise ValueError("Acceptance record escaped its canonical root.")
            record = cls._load_record(record_path, relative.as_posix())
            if record.record_id in record_ids:
                raise ValueError("Acceptance record ids must be unique.")
            record_ids.add(record.record_id)
            records.append(record)
        known = {record.record_id for record in records}
        if any(parent not in known for record in records for parent in record.supersedes):
            raise ValueError("Superseded acceptance records must exist in the registry.")
        return cls(path, tuple(records))

    @classmethod
    def _load_record(cls, path: Path, relative_path: str) -> AcceptanceRecord:
        payload = json.loads(path.read_text("utf-8"))
        if payload.get("schema") != cls.RECORD_SCHEMA:
            raise ValueError("Unsupported acceptance record schema.")
        if payload.get("record_state") != "canonical":
            raise ValueError("Draft acceptance cannot enter the canonical registry.")
        authority = payload.get("decision_authority")
        if not isinstance(authority, dict) or authority.get("kind") != "authenticated_owner":
            raise ValueError("Canonical acceptance requires authenticated owner authority.")
        experience = payload.get("experience")
        if not isinstance(experience, dict) or set(experience) != cls.REQUIRED_DIMENSIONS:
            raise ValueError("Acceptance record has incomplete experience dimensions.")
        tested_at = datetime.fromisoformat(str(payload["tested_at"]).replace("Z", "+00:00"))
        if tested_at.tzinfo is None:
            raise ValueError("Acceptance record time must include a timezone.")
        return AcceptanceRecord(
            record_id=str(payload["record_id"]).strip(),
            capability_id=str(payload["capability_id"]).strip(),
            decision=AcceptanceDecision(str(payload["decision"])),
            platform=str(payload["scope"]["platform"]).strip(),
            build_id=str(payload["scope"]["build_id"]).strip(),
            source_revision=str(payload["scope"]["source_revision"]).strip(),
            theme=(str(payload["scope"]["theme"]).strip() if payload["scope"]["theme"] is not None else None),
            configuration_reference=(
                str(payload["scope"]["configuration_reference"]).strip()
                if payload["scope"]["configuration_reference"] is not None
                else None
            ),
            tested_at=tested_at,
            record_path=relative_path,
            supersedes=tuple(str(item) for item in payload.get("supersedes", ())),
        )

    def snapshot(self) -> AcceptanceRegistrySnapshot:
        superseded = {item for record in self._records for item in record.supersedes}
        current: dict[
            tuple[str, str, str, str, str | None, str | None], AcceptanceRecord
        ] = {}
        for record in sorted(self._records, key=lambda item: (item.tested_at, item.record_id)):
            if record.record_id not in superseded:
                if record.scope_key in current:
                    raise ValueError(
                        "A current acceptance scope requires explicit supersession, not silent replacement."
                    )
                current[record.scope_key] = record
        identity = json.dumps(
            [
                [
                    record.record_id,
                    record.capability_id,
                    record.decision.value,
                    record.platform,
                    record.build_id,
                    record.source_revision,
                    record.theme,
                    record.configuration_reference,
                    record.tested_at.isoformat(),
                    record.record_path,
                    record.supersedes,
                ]
                for record in self._records
            ],
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        return AcceptanceRegistrySnapshot(
            schema=self.SCHEMA,
            snapshot_id=hashlib.sha256(identity).hexdigest(),
            records=self._records,
            current=MappingProxyType(current),
        )
