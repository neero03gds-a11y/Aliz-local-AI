from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from Core.skill_runtime import SkillRequest, SkillStatus
from Skills.workspace_project_orientation import WorkspaceProjectOrientationSkill


def test_workspace_orientation_reports_metadata_without_reading_or_changing_content() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "Docs").mkdir()
        (root / ".venv").mkdir()
        (root / "main.py").write_text("secret source content", encoding="utf-8")
        (root / "README.md").write_text("secret documentation content", encoding="utf-8")
        (root / "Docs" / "PLAN.md").write_text("secret plan content", encoding="utf-8")
        (root / ".venv" / "ignored.py").write_text("ignored", encoding="utf-8")

        skill = WorkspaceProjectOrientationSkill()
        result = skill.execute(None, SkillRequest(skill.descriptor.id, parameters={"workspace": str(root)}))

        assert result.status is SkillStatus.SUCCESS
        assert result.payload["workspace"] == str(root.resolve())
        assert result.payload["files_scanned"] == 3
        assert result.payload["languages"] == {".md": 2, ".py": 1}
        assert result.payload["documents"] == ("Docs/PLAN.md", "README.md")
        assert result.payload["potential_entry_points"] == ("README.md", "main.py")
        assert "secret source content" not in result.payload["human_summary"]
        assert (root / "main.py").read_text(encoding="utf-8") == "secret source content"


def test_workspace_orientation_requires_an_explicit_accessible_workspace() -> None:
    skill = WorkspaceProjectOrientationSkill()
    missing = skill.execute(None, SkillRequest(skill.descriptor.id))
    invalid = skill.execute(None, SkillRequest(skill.descriptor.id, parameters={"workspace": "/not/a/real/workspace"}))

    assert missing.status is SkillStatus.FAILED
    assert missing.reason == "An explicit workspace parameter is required."
    assert invalid.status is SkillStatus.FAILED
    assert invalid.reason == "The explicit workspace path is not an accessible directory."
