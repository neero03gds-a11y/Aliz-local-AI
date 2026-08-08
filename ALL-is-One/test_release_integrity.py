from pathlib import Path

from Core.integrity import IntegrityService
from Core.release_integrity import compare_release_manifest


def _minimal_project(root: Path) -> None:
    for relative in (
        "ALL-is-One/Core",
        "ALL-is-One/Engine",
        "ALL-is-One/Platform",
        "ALL-is-One/Skills",
        "ALL-is-One/Interaction",
        "ALL-is-One/config",
        "Docs/Constitution",
    ):
        (root / relative).mkdir(parents=True, exist_ok=True)
    (root / "ALL-is-One/Core/example.py").write_text("VALUE = 1\n", encoding="utf-8")
    (root / "ALL-is-One/main.py").write_text("pass\n", encoding="utf-8")
    (root / "ALL-is-One/config/engine.example.json").write_text("{}\n", encoding="utf-8")
    (root / "requirements.txt").write_text("\n", encoding="utf-8")
    (root / "Docs/Constitution/ALL_IS_ONE_ALKOTMANY.md").write_text("constitution\n", encoding="utf-8")


def test_release_manifest_matches_deliberately_generated_sources(tmp_path: Path) -> None:
    _minimal_project(tmp_path)
    IntegrityService(tmp_path).write_local_manifest()
    assert compare_release_manifest(tmp_path) == ()


def test_release_manifest_detects_modified_and_new_managed_sources(tmp_path: Path) -> None:
    _minimal_project(tmp_path)
    IntegrityService(tmp_path).write_local_manifest()
    (tmp_path / "ALL-is-One/Core/example.py").write_text("VALUE = 2\n", encoding="utf-8")
    (tmp_path / "ALL-is-One/Skills/new_skill.py").write_text("pass\n", encoding="utf-8")
    differences = compare_release_manifest(tmp_path)
    assert {item.path for item in differences} == {
        "ALL-is-One/Core/example.py",
        "ALL-is-One/Skills/new_skill.py",
    }
