"""Read-only orientation over platform-discovered applications and tools."""

from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone

from Core.runtime import CoreRuntime
from Core.skill_runtime import SkillDescriptor, SkillRequest, SkillResult, SkillStatus


class PlatformEnvironmentOrientationSkill:
    """Present a platform-neutral view of locally discovered environment tools."""

    descriptor = SkillDescriptor(
        id="platform.environment_orientation",
        name="Platform & Development Environment Orientation",
        description="Reports read-only, discovered local applications and available development tools.",
        required_capabilities=("platform",),
    )

    def execute(self, runtime: CoreRuntime, request: SkillRequest) -> SkillResult:
        if runtime.self_model is None:
            return SkillResult(
                request.id,
                self.descriptor.id,
                SkillStatus.FAILED,
                datetime.now(timezone.utc),
                reason="Self Model Service is unavailable.",
            )
        snapshot = runtime.self_model.inspect(runtime)
        capabilities = snapshot.capabilities.details
        platform = _details(capabilities.get("platform"))
        application_details = _details(capabilities.get("applications"))
        tool_details = _details(capabilities.get("developer_tools"))
        applications = _applications(application_details.get("catalog"))
        tools = _available_tools(tool_details.get("catalog"))
        payload: dict[str, object] = {
            "platform": dict(platform),
            "installed_application_count": int(application_details.get("installed_count", len(applications))),
            "applications": applications,
            "available_tools": tools,
            "self_model_created_at": snapshot.created_at.isoformat(),
        }
        payload["human_summary"] = self._summary(payload)
        return SkillResult(request.id, self.descriptor.id, SkillStatus.SUCCESS, datetime.now(timezone.utc), payload)

    @staticmethod
    def _summary(payload: Mapping[str, object]) -> str:
        platform = _details(payload.get("platform"))
        system = str(platform.get("system") or "ismeretlen platform")
        tools = payload.get("available_tools")
        tool_text = (
            ", ".join(
                f"{tool.get('id')} ({tool.get('role') or 'ismeretlen szerep'})"
                for tool in tools
            )
            if isinstance(tools, tuple)
            else "nincs felismerhető eszköz"
        )
        return (
            f"Platform: {system}.\n"
            f"Telepített alkalmazások: {payload['installed_application_count']}; a teljes leltár diagnosztikai nézetben érhető el.\n"
            f"Elérhető helyi eszközök: {tool_text}.\n"
            "Ez read-only környezeti leltár; az ALL-is-One nem indított és nem vezérelt alkalmazást."
        )


def _details(value: object) -> Mapping[str, object]:
    if not isinstance(value, Mapping):
        return {}
    nested = value.get("details")
    return nested if isinstance(nested, Mapping) else value


def _applications(value: object) -> tuple[Mapping[str, str | None], ...]:
    if not isinstance(value, tuple):
        return ()
    applications: list[Mapping[str, str | None]] = []
    for application in value:
        if not isinstance(application, Mapping):
            continue
        name = application.get("name")
        if not isinstance(name, str) or not name.strip():
            continue
        applications.append(
            {
                "name": name,
                "bundle_id": application.get("bundle_id") if isinstance(application.get("bundle_id"), str) else None,
                "version": application.get("version") if isinstance(application.get("version"), str) else None,
            }
        )
    return tuple(applications)


def _available_tools(value: object) -> tuple[Mapping[str, str], ...]:
    if not isinstance(value, Mapping):
        return ()
    tools: list[Mapping[str, str]] = []
    for identifier, details in sorted(value.items()):
        if not isinstance(identifier, str) or not isinstance(details, Mapping) or details.get("available") is not True:
            continue
        tools.append(
            {
                "id": identifier,
                "command": str(details.get("command") or identifier),
                "role": str(details.get("role") or "unknown"),
            }
        )
    return tuple(tools)
