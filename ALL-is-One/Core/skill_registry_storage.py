"""Atomic user-state persistence for the reviewed Skill Registry."""

from __future__ import annotations

import json
import os
from pathlib import Path
from uuid import uuid4

from Core.skill_registry_transaction import SkillRegistryEntry, SkillRegistryState


class SkillRegistryStorage:
    SCHEMA = "all-is-one.skill-registry.v1"

    def load(self, path: str | Path) -> SkillRegistryState:
        target = self._target(path)
        if not target.exists():
            return SkillRegistryState(0, {})
        if target.is_symlink() or not target.is_file():
            raise ValueError("Skill Registry path must be a regular non-symlink file.")
        payload = json.loads(target.read_text(encoding="utf-8"))
        if payload.get("schema") != self.SCHEMA or not isinstance(payload.get("entries"), list):
            raise ValueError("Unsupported Skill Registry storage schema.")
        entries: dict[str, SkillRegistryEntry] = {}
        for raw in payload["entries"]:
            entry = SkillRegistryEntry(
                str(raw["skill_id"]), str(raw["version"]), str(raw["content_digest"]),
                str(raw["activation_authorization_id"]),
            )
            if entry.skill_id in entries:
                raise ValueError("Stored Skill Registry identifiers must be unique.")
            entries[entry.skill_id] = entry
        consumed = tuple(str(item) for item in payload.get("consumed_authorization_ids", ()))
        return SkillRegistryState(int(payload["revision"]), entries, consumed)

    def commit(self, path: str | Path, state: SkillRegistryState, *, expected_revision: int) -> None:
        target = self._target(path)
        target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        current = self.load(target)
        if current.revision != expected_revision or state.revision != expected_revision + 1:
            raise ValueError("Persistent Skill Registry revision conflict.")
        payload = {
            "schema": self.SCHEMA,
            "revision": state.revision,
            "entries": [
                {
                    "skill_id": item.skill_id, "version": item.version,
                    "content_digest": item.content_digest,
                    "activation_authorization_id": item.activation_authorization_id,
                }
                for item in sorted(state.entries.values(), key=lambda value: value.skill_id)
            ],
            "consumed_authorization_ids": list(state.consumed_authorization_ids),
        }
        temporary = target.with_name(f".{target.name}.{uuid4().hex}.tmp")
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        descriptor = os.open(temporary, flags, 0o600)
        try:
            data = (json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
            os.write(descriptor, data)
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        os.replace(temporary, target)

    @staticmethod
    def _target(path: str | Path) -> Path:
        target = Path(path)
        if not target.name or target.name in {".", ".."}:
            raise ValueError("Skill Registry path requires a file name.")
        return target
