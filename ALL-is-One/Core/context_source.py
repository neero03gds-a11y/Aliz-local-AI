"""Transform only known read-only Skill results into reviewable Task Context."""

from __future__ import annotations

from pathlib import Path
from typing import Mapping

from Core.skill_runtime import SkillResult, SkillStatus
from Core.task_context import TaskContextFact, TaskContextPack, TaskContextScope


class VerifiedContextSource:
    """Core-owned selection rules for the first permitted Context Pack source."""

    _WORKSPACE_SKILL_ID = "workspace.project_orientation"

    @classmethod
    def from_workspace_orientation(cls, result: SkillResult) -> TaskContextPack:
        """Select aggregate facts only; never pass a path, filename list or content."""
        if result.skill_id != cls._WORKSPACE_SKILL_ID or result.status is not SkillStatus.SUCCESS:
            raise ValueError("A successful Workspace Orientation result is required for Task Context.")
        payload = result.payload
        workspace = payload.get("workspace")
        repository = payload.get("repository")
        languages = payload.get("languages")
        if not isinstance(workspace, str) or not isinstance(repository, Mapping) or not isinstance(languages, Mapping):
            raise ValueError("Workspace Orientation result is missing verified aggregate facts.")
        name = Path(workspace).name
        if not name:
            raise ValueError("Workspace Orientation result has no workspace name.")
        language_summary = cls._language_summary(languages)
        facts = (
            TaskContextFact("workspace_name", name, cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE),
            TaskContextFact(
                "repository_detected",
                "yes" if repository.get("detected") is True else "no",
                cls._WORKSPACE_SKILL_ID,
                TaskContextScope.WORKSPACE,
            ),
            TaskContextFact(
                "repository_branch",
                str(repository.get("branch") or "not_available"),
                cls._WORKSPACE_SKILL_ID,
                TaskContextScope.WORKSPACE,
            ),
            TaskContextFact(
                "repository_clean",
                cls._boolean_text(repository.get("clean")),
                cls._WORKSPACE_SKILL_ID,
                TaskContextScope.WORKSPACE,
            ),
            TaskContextFact(
                "files_scanned", str(cls._non_negative_int(payload.get("files_scanned"))),
                cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE,
            ),
            TaskContextFact(
                "directories_scanned", str(cls._non_negative_int(payload.get("directories_scanned"))),
                cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE,
            ),
            TaskContextFact("language_summary", language_summary, cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE),
            TaskContextFact(
                "document_count", str(cls._sequence_count(payload.get("documents"))),
                cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE,
            ),
            TaskContextFact(
                "entry_point_count", str(cls._sequence_count(payload.get("potential_entry_points"))),
                cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE,
            ),
            TaskContextFact(
                "scan_truncated", cls._boolean_text(payload.get("scan_truncated")),
                cls._WORKSPACE_SKILL_ID, TaskContextScope.WORKSPACE,
            ),
        )
        return TaskContextPack(
            "workspace_orientation_summary",
            facts,
            {"source_skill": cls._WORKSPACE_SKILL_ID, "selection": "core_allowlist_v1"},
        )

    @staticmethod
    def _language_summary(languages: Mapping[object, object]) -> str:
        selected = sorted(
            ((str(key), value) for key, value in languages.items() if isinstance(value, int) and value >= 0),
            key=lambda item: item[0],
        )[:6]
        return ", ".join(f"{name}:{count}" for name, count in selected) or "not_available"

    @staticmethod
    def _boolean_text(value: object) -> str:
        return "yes" if value is True else "no" if value is False else "not_available"

    @staticmethod
    def _non_negative_int(value: object) -> int:
        return value if isinstance(value, int) and value >= 0 else 0

    @staticmethod
    def _sequence_count(value: object) -> int:
        return len(value) if isinstance(value, (tuple, list)) else 0
