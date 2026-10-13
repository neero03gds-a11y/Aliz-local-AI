"""Core-owned compatibility facade; use only through the composed Core.

Methods retain the original Core lock, lifecycle and authority checks.
This is a source responsibility split, not a separate security principal.
"""
from __future__ import annotations

from collections.abc import Mapping
from Core.skill_runtime import SkillRequest, SkillResult
from Platform.resource_candidate import LocalResourceCandidate, LocalResourceKind
from Core.lifecycle_state import CoreState


class CapabilityCoreFacade:
    def describe_integrations(self, *, platform: str | None = None) -> tuple[dict[str, object], ...]:
        """Return declared technical boundaries, never an execution handle."""
        return tuple(dict(descriptor.describe()) for descriptor in self._integrations.all(platform=platform))

    def run_skill(self, request: SkillRequest) -> SkillResult:
        """Run an explicit, capability-checked read-only Skill without side effects."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can run Skills only in READY state.")
            runtime = self.runtime
        return self._skills.execute(runtime, request)

    def search_local_resources(
        self,
        name_query: str,
        *,
        maximum_results: int = 20,
        kind: LocalResourceKind | None = None,
    ) -> tuple[LocalResourceCandidate, ...]:
        """Request only Platform-provided local resource facts through the Core.

        This is not a permission to use an item.  Selection and every visible
        operation remain separate Core-evaluated actions.
        """
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can search local resources only in READY state.")
            platform_adapter = self.runtime.engine_runtime.platform
        return platform_adapter.search_local_resources(
            name_query, maximum_results=maximum_results, kind=kind
        )

    def find_known_applications(
        self, name_query: str, *, maximum_results: int = 10
    ) -> tuple[dict[str, str], ...]:
        """Return only Platform-discovered application facts matching one name.

        This is a read-only Core query.  It deliberately exposes neither a
        generic executable path nor an application-launch operation; a later
        Interaction request must still select an exact catalog result and use
        the existing ApprovedAction boundary.
        """
        if not name_query.strip() or maximum_results < 1:
            raise ValueError("Application lookup requires a name and a positive result limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can search known applications only in READY state.")
            capability = self.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        query = self._normalise_application_name(name_query)
        matches: list[dict[str, str]] = []
        for item in catalog:
            if not isinstance(item, Mapping):
                continue
            name, path = item.get("name"), item.get("path")
            if not isinstance(name, str) or not isinstance(path, str):
                continue
            candidate = self._normalise_application_name(name)
            bundle_id = item.get("bundle_id")
            is_vscode_alias = (
                query == "visual studio code" and bundle_id == "com.microsoft.VSCode"
            )
            is_name_match = query == candidate or (len(query) >= 5 and query in candidate)
            if is_vscode_alias or is_name_match:
                matches.append({"name": name, "path": path})
        return tuple(sorted(matches, key=lambda item: (item["name"].casefold(), item["path"])))[:maximum_results]

    def describe_known_applications(self, *, maximum_results: int = 30) -> tuple[dict[str, str], ...]:
        """Return bounded, read-only names of Platform-discovered applications.

        This is an orientation query only.  It intentionally does not return a
        path, ApprovedAction or launch capability; opening a named application
        still goes through the separate proposal and authorisation boundary.
        """
        if maximum_results < 1:
            raise ValueError("Application listing requires a positive result limit.")
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can list known applications only in READY state.")
            capability = self.runtime.capabilities.get("applications")
        catalog = capability.details.get("catalog", ()) if capability is not None else ()
        applications: list[dict[str, str]] = []
        for item in catalog:
            if not isinstance(item, Mapping):
                continue
            name = item.get("name")
            if isinstance(name, str) and name.strip():
                applications.append({"name": name})
        unique = {item["name"]: item for item in applications}
        return tuple(sorted(unique.values(), key=lambda item: item["name"].casefold()))[:maximum_results]

    def describe_shortcuts(self, *, maximum_results: int = 50) -> tuple[str, ...]:
        """Return only bounded, native, read-only Shortcut names through Platform."""
        with self._lock:
            if self._state is not CoreState.READY:
                raise RuntimeError("Core can list Shortcuts only in READY state.")
            platform_adapter = self.runtime.engine_runtime.platform
        return platform_adapter.list_shortcuts(maximum_results=maximum_results)

    @staticmethod
    def _normalise_application_name(value: str) -> str:
        return " ".join("".join(character if character.isalnum() else " " for character in value.casefold()).split())
