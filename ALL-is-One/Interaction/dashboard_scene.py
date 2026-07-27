"""Presentation-only mapping for the static and orbital Dashboard.

The mapper receives the Core-owned ``dashboard_snapshot.v1`` read model and
returns named visual slots.  It never receives Core handles and deliberately
does not describe clickable actions: the scene is an honest representation of
what the Dashboard may show, not a second control plane.
"""

from __future__ import annotations

from types import MappingProxyType
from typing import Mapping


_REQUIRED_SCHEMA = "dashboard_snapshot.v1"
_SCENE_SCHEMA = "dashboard_scene.v1"

_SATELLITE_IDS = (
    "platform",
    "ai",
    "skills",
    "integrations",
    "tasks",
    "activity",
    "proposals",
    "monitors",
    "communication",
)


def describe_dashboard_scene(snapshot: Mapping[str, object]) -> Mapping[str, object]:
    """Turn one verified Dashboard snapshot into bounded visual placement data.

    The placements follow the agreed visual language: Earth is the Core/system,
    the ring is Security, the Moon is Context/Knowledge/Storage, and satellites
    are independent supporting domains.  Missing Core domains stay visibly
    ``unknown`` instead of becoming simulated healthy objects.
    """
    if snapshot.get("schema") != _REQUIRED_SCHEMA:
        raise ValueError("Dashboard scene requires dashboard_snapshot.v1.")
    raw_domains = snapshot.get("domains")
    if not isinstance(raw_domains, (list, tuple)):
        raise ValueError("Dashboard scene requires a domain list.")

    domains: dict[str, Mapping[str, object]] = {}
    for raw_domain in raw_domains:
        if not isinstance(raw_domain, Mapping):
            continue
        identifier = raw_domain.get("id")
        if isinstance(identifier, str) and identifier:
            domains[identifier] = _visual_domain(raw_domain)

    overview = snapshot.get("overview")
    safe_overview = dict(overview) if isinstance(overview, Mapping) else {}
    satellites = tuple(_slot(identifier, domains) for identifier in _SATELLITE_IDS)
    return MappingProxyType(
        {
            "schema": _SCENE_SCHEMA,
            "snapshot_schema": _REQUIRED_SCHEMA,
            "generated_at": snapshot.get("generated_at"),
            "overview": safe_overview,
            "objects": MappingProxyType(
                {
                    "earth": _slot("system", domains, fallback_label="Rendszer"),
                    "ring": _slot("security", domains, fallback_label="Biztonság és jogosultság"),
                    "moon": _slot("storage", domains, fallback_label="Context, tudás és tárhely"),
                    "satellites": satellites,
                }
            ),
        }
    )


def _slot(
    identifier: str,
    domains: Mapping[str, Mapping[str, object]],
    *,
    fallback_label: str | None = None,
) -> Mapping[str, object]:
    domain = domains.get(identifier)
    if domain is not None:
        return MappingProxyType({"id": identifier, **domain})
    return MappingProxyType(
        {
            "id": identifier,
            "label": fallback_label or identifier.replace("_", " ").title(),
            "origin": "unknown",
            "status": "not_available",
            "details": MappingProxyType({}),
        }
    )


def _visual_domain(domain: Mapping[str, object]) -> Mapping[str, object]:
    """Keep the scene limited to fields already made safe by the Gateway."""
    details = domain.get("details")
    return MappingProxyType(
        {
            "label": str(domain.get("label", "Ismeretlen")),
            "origin": str(domain.get("origin", "unknown")),
            "status": str(domain.get("status", "unknown")),
            "details": MappingProxyType(dict(details)) if isinstance(details, Mapping) else MappingProxyType({}),
        }
    )
