"""Persistent Developer Alpha release-channel metadata without installation authority."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import StrEnum
import json
from pathlib import Path
from typing import Any


class AlphaReleaseChannel(StrEnum):
    ALPHA_CANDIDATE = "alpha-candidate"
    ALPHA_CURRENT = "alpha-current"
    LAST_KNOWN_GOOD = "last-known-good"


@dataclass(frozen=True, slots=True)
class AlphaReleaseReference:
    build_identity: str
    distribution_path: str
    integrity_manifest_sha256: str
    recorded_at: str
    personally_accepted: bool = False

    def __post_init__(self) -> None:
        if not self.build_identity.strip():
            raise ValueError("Alpha release build identity is required.")
        path = Path(self.distribution_path).expanduser()
        if not path.is_absolute():
            raise ValueError("Alpha release distribution path must be absolute.")
        if len(self.integrity_manifest_sha256) != 64 or any(
            character not in "0123456789abcdef" for character in self.integrity_manifest_sha256
        ):
            raise ValueError("Alpha release integrity digest must be lowercase SHA-256.")
        moment = datetime.fromisoformat(self.recorded_at)
        if moment.tzinfo is None:
            raise ValueError("Alpha release timestamp must include a timezone.")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "AlphaReleaseReference":
        return cls(
            build_identity=_required_string(payload, "build_identity"),
            distribution_path=_required_string(payload, "distribution_path"),
            integrity_manifest_sha256=_required_string(payload, "integrity_manifest_sha256"),
            recorded_at=_required_string(payload, "recorded_at"),
            personally_accepted=payload.get("personally_accepted", False) is True,
        )


class AlphaReleaseChannelRegistry:
    """Record verified Alpha references; never install, delete or execute them."""

    SCHEMA = "developer_alpha_release_channels.v1"

    def __init__(self, state_file: str | Path) -> None:
        self._state_file = Path(state_file).expanduser().resolve()
        self._channels = self._load()

    def snapshot(self) -> dict[str, Any]:
        return {
            "schema": self.SCHEMA,
            "channels": {
                channel.value: reference.to_dict()
                for channel, reference in sorted(self._channels.items(), key=lambda item: item[0].value)
            },
        }

    def get(self, channel: AlphaReleaseChannel) -> AlphaReleaseReference | None:
        return self._channels.get(channel)

    def register_verified_candidate(
        self,
        *,
        distribution_path: str | Path,
        preflight_report: dict[str, Any],
        integrity_manifest_sha256: str,
        recorded_at: datetime | None = None,
    ) -> AlphaReleaseReference:
        if preflight_report.get("schema") != "developer_alpha_candidate_preflight.v1":
            raise ValueError("Unsupported Developer Alpha preflight report.")
        if preflight_report.get("preflight_ready") is not True:
            raise ValueError("Only a verified Alpha candidate can enter the release registry.")
        build_identity = preflight_report.get("build_identity")
        if not isinstance(build_identity, str) or not build_identity.strip():
            raise ValueError("Verified Alpha candidate has no build identity.")
        reference = AlphaReleaseReference(
            build_identity=build_identity,
            distribution_path=str(Path(distribution_path).expanduser().resolve()),
            integrity_manifest_sha256=integrity_manifest_sha256,
            recorded_at=(recorded_at or datetime.now(timezone.utc)).isoformat(),
        )
        self._channels[AlphaReleaseChannel.ALPHA_CANDIDATE] = reference
        self._persist()
        return reference

    def accept_candidate(
        self,
        *,
        build_identity: str,
        personally_accepted: bool,
    ) -> AlphaReleaseReference:
        if not personally_accepted:
            raise PermissionError("Personal acceptance is required for Alpha promotion.")
        candidate = self._channels.get(AlphaReleaseChannel.ALPHA_CANDIDATE)
        if candidate is None or candidate.build_identity != build_identity:
            raise ValueError("The requested build is not the current Alpha candidate.")
        current = self._channels.get(AlphaReleaseChannel.ALPHA_CURRENT)
        if current is not None:
            self._channels[AlphaReleaseChannel.LAST_KNOWN_GOOD] = current
        accepted = AlphaReleaseReference(
            build_identity=candidate.build_identity,
            distribution_path=candidate.distribution_path,
            integrity_manifest_sha256=candidate.integrity_manifest_sha256,
            recorded_at=candidate.recorded_at,
            personally_accepted=True,
        )
        self._channels[AlphaReleaseChannel.ALPHA_CURRENT] = accepted
        del self._channels[AlphaReleaseChannel.ALPHA_CANDIDATE]
        self._persist()
        return accepted

    def rollback_reference(self) -> AlphaReleaseReference | None:
        """Return the rollback target without applying it."""

        return self._channels.get(AlphaReleaseChannel.LAST_KNOWN_GOOD)

    def _load(self) -> dict[AlphaReleaseChannel, AlphaReleaseReference]:
        if not self._state_file.is_file():
            return {}
        try:
            payload = json.loads(self._state_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError("Developer Alpha release-channel state is unreadable.") from error
        if payload.get("schema") != self.SCHEMA or not isinstance(payload.get("channels"), dict):
            raise ValueError("Unsupported Developer Alpha release-channel state.")
        channels: dict[AlphaReleaseChannel, AlphaReleaseReference] = {}
        for name, value in payload["channels"].items():
            try:
                channel = AlphaReleaseChannel(name)
            except ValueError as error:
                raise ValueError(f"Unsupported Developer Alpha release channel: {name}") from error
            if not isinstance(value, dict):
                raise ValueError(f"Invalid Developer Alpha release reference: {name}")
            channels[channel] = AlphaReleaseReference.from_dict(value)
        return channels

    def _persist(self) -> None:
        self._state_file.parent.mkdir(parents=True, exist_ok=True)
        temporary = self._state_file.with_suffix(f"{self._state_file.suffix}.tmp")
        temporary.write_text(
            json.dumps(self.snapshot(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.chmod(0o600)
        temporary.replace(self._state_file)


def _required_string(payload: dict[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Alpha release reference requires {key}.")
    return value
