"""Release-manifest and Birth State binding for Foundation Knowledge."""

from __future__ import annotations

import json
from collections.abc import Iterable
from pathlib import Path

from Core.birth_state import BirthStateSnapshot
from Core.foundation_knowledge_release import FoundationKnowledgeRelease


class FoundationKnowledgeIntegrityService:
    def verify_release_manifest(
        self, release: FoundationKnowledgeRelease, *, project_root: str | Path,
        manifest_path: str | Path, pack_paths: Iterable[str | Path],
    ) -> None:
        root = Path(project_root).resolve()
        payload = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
        entries = {str(item["path"]): str(item["sha256"]) for item in payload.get("entries", ())}
        paths = tuple(Path(path).resolve() for path in pack_paths)
        relative = tuple(path.relative_to(root).as_posix() for path in paths)
        actual = tuple(entries.get(path) for path in relative)
        if len(paths) != len(release.pack_digests) or actual != release.pack_digests:
            raise ValueError("Foundation Knowledge release does not match the exact release manifest.")

    def bind_birth_state(self, release: FoundationKnowledgeRelease, snapshot: BirthStateSnapshot) -> None:
        if release.pack_ids != snapshot.pack_ids:
            raise ValueError("Birth State pack identities do not match the Foundation Knowledge release.")
        if release.pack_digests != snapshot.source_digests or release.item_count != snapshot.item_count:
            raise ValueError("Birth State content does not match the exact Foundation Knowledge release.")
