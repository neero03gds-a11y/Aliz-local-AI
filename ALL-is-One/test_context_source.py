from pathlib import Path
from tempfile import TemporaryDirectory

from Core.context_source import VerifiedContextSource
from Core.skill_runtime import SkillRequest
from Skills.workspace_project_orientation import WorkspaceProjectOrientationSkill


def test_workspace_orientation_becomes_a_path_free_aggregate_context_pack() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory) / "Private Project"
        root.mkdir()
        (root / "main.py").write_text("private source", encoding="utf-8")
        (root / "README.md").write_text("private documentation", encoding="utf-8")
        result = WorkspaceProjectOrientationSkill().execute(
            None,
            SkillRequest("workspace.project_orientation", parameters={"workspace": str(root)}),
        )

        pack = VerifiedContextSource.from_workspace_orientation(result)
        displayed = {item["key"]: item["value"] for item in pack.display_facts()}
        provider_text = pack.render_for_provider()

        assert displayed["workspace_name"] == "Private Project"
        assert str(root.resolve()) not in provider_text
        assert "main.py" not in provider_text
        assert "private source" not in provider_text
        assert pack.metadata["source_skill"] == "workspace.project_orientation"
