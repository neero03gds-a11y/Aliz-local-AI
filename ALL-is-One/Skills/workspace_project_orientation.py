"""Read-only, deterministic orientation of an explicitly selected workspace."""

from __future__ import annotations

import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import subprocess

from Core.runtime import CoreRuntime
from Core.skill_runtime import SkillDescriptor, SkillRequest, SkillResult, SkillStatus


class WorkspaceProjectOrientationSkill:
    """Describe a workspace from filesystem metadata and read-only Git inspection."""

    _IGNORED_NAMES = frozenset({".git", ".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".DS_Store"})
    _MAX_FILES = 5_000
    _CANONICAL_FILENAMES = frozenset({"README.md", "pyproject.toml", "requirements.txt", "main.py", "package.json"})

    descriptor = SkillDescriptor(
        id="workspace.project_orientation",
        name="Workspace Project Orientation",
        description="Read-only project structure, documentation and Git-state orientation for one explicit workspace.",
    )

    def execute(self, runtime: CoreRuntime, request: SkillRequest) -> SkillResult:
        workspace_value = request.parameters.get("workspace")
        if workspace_value is None:
            return self._failure(request, "An explicit workspace parameter is required.")
        root = Path(workspace_value).expanduser().resolve()
        if not root.is_dir():
            return self._failure(request, "The explicit workspace path is not an accessible directory.")

        files, directories, suffixes, documents, entry_points, truncated = self._inspect_tree(root)
        repository = self._git_summary(root)
        payload: dict[str, object] = {
            "workspace": str(root),
            "repository": repository,
            "files_scanned": files,
            "directories_scanned": directories,
            "scan_truncated": truncated,
            "languages": dict(sorted(suffixes.items())),
            "documents": tuple(documents),
            "potential_entry_points": tuple(entry_points),
            "ignored_names": tuple(sorted(self._IGNORED_NAMES)),
        }
        payload["human_summary"] = self._summary(payload)
        return SkillResult(request.id, self.descriptor.id, SkillStatus.SUCCESS, datetime.now(timezone.utc), payload)

    def _inspect_tree(self, root: Path) -> tuple[int, int, Counter[str], list[str], list[str], bool]:
        files = directories = 0
        suffixes: Counter[str] = Counter()
        documents: list[str] = []
        entry_points: list[str] = []
        truncated = False
        for directory, names, filenames in os.walk(root, followlinks=False):
            path = Path(directory)
            names[:] = sorted(name for name in names if name not in self._IGNORED_NAMES)
            directories += len(names)
            for filename in sorted(filenames):
                if filename in self._IGNORED_NAMES:
                    continue
                candidate = path / filename
                if candidate.is_symlink():
                    continue
                files += 1
                relative = candidate.relative_to(root).as_posix()
                suffix = candidate.suffix.lower()
                if suffix:
                    suffixes[suffix] += 1
                if suffix in {".md", ".rst", ".txt"}:
                    documents.append(relative)
                if filename in self._CANONICAL_FILENAMES:
                    entry_points.append(relative)
                if files >= self._MAX_FILES:
                    truncated = True
                    return files, directories, suffixes, sorted(documents)[:100], sorted(entry_points)[:50], truncated
        return files, directories, suffixes, sorted(documents)[:100], sorted(entry_points)[:50], truncated

    @staticmethod
    def _git_summary(root: Path) -> dict[str, object]:
        try:
            completed = subprocess.run(
                ["git", "-C", str(root), "status", "--porcelain=v1", "--branch"],
                capture_output=True,
                text=True,
                check=False,
                timeout=5,
            )
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return {"detected": False, "branch": None, "clean": None, "changed_entries": 0}
        if completed.returncode != 0:
            return {"detected": False, "branch": None, "clean": None, "changed_entries": 0}
        lines = completed.stdout.splitlines()
        branch = lines[0][3:] if lines and lines[0].startswith("## ") else None
        changes = lines[1:] if lines else []
        return {"detected": True, "branch": branch, "clean": not changes, "changed_entries": len(changes)}

    @staticmethod
    def _summary(payload: dict[str, object]) -> str:
        repository = payload["repository"]
        assert isinstance(repository, dict)
        if not repository["detected"]:
            git_text = "nem Git-tár"
        else:
            cleanliness = "tiszta" if repository["clean"] else f"{repository['changed_entries']} változás"
            git_text = f"Git: {repository['branch'] or 'ismeretlen ág'}, {cleanliness}"
        languages = payload["languages"]
        assert isinstance(languages, dict)
        language_text = ", ".join(f"{suffix}: {count}" for suffix, count in languages.items()) or "nincs felismert kiterjesztés"
        return (
            f"Workspace feltérképezve: {payload['workspace']}\n"
            f"{git_text}\n"
            f"Fájlok: {payload['files_scanned']}; könyvtárak: {payload['directories_scanned']}.\n"
            f"Kiterjesztések: {language_text}.\n"
            f"Dokumentumok: {len(payload['documents'])}; lehetséges belépési pontok: {len(payload['potential_entry_points'])}."
        )

    def _failure(self, request: SkillRequest, reason: str) -> SkillResult:
        return SkillResult(request.id, self.descriptor.id, SkillStatus.FAILED, datetime.now(timezone.utc), reason=reason)
