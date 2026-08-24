import json
from pathlib import Path

import pytest

from Core.birth_state import BirthStateLoader
from Core.foundation_knowledge_integrity import FoundationKnowledgeIntegrityService
from Core.foundation_knowledge_release import FoundationKnowledgeReleaseService


ROOT = Path(__file__).parent.parent
PACKS = tuple(ROOT / "ALL-is-One" / "Knowledge" / f"foundation_knowledge_21_2{suffix}.json" for suffix in "abcdefghijklm")


def test_release_matches_manifest_and_birth_state() -> None:
    release = FoundationKnowledgeReleaseService().bind("knowledge:alpha:minimum", PACKS)
    snapshot = BirthStateLoader().load(PACKS)
    service = FoundationKnowledgeIntegrityService()
    service.verify_release_manifest(release, project_root=ROOT, manifest_path=ROOT / "integrity_manifest.json", pack_paths=PACKS)
    service.bind_birth_state(release, snapshot)


def test_release_rejects_stale_manifest_digest(tmp_path) -> None:
    release = FoundationKnowledgeReleaseService().bind("knowledge:alpha:minimum", PACKS)
    manifest = json.loads((ROOT / "integrity_manifest.json").read_text(encoding="utf-8"))
    target = PACKS[0].relative_to(ROOT).as_posix()
    next(item for item in manifest["entries"] if item["path"] == target)["sha256"] = "0" * 64
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="exact release manifest"):
        FoundationKnowledgeIntegrityService().verify_release_manifest(release, project_root=ROOT, manifest_path=path, pack_paths=PACKS)
