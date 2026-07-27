from __future__ import annotations

import pytest

from Interaction.dashboard_scene import describe_dashboard_scene


def test_dashboard_scene_maps_verified_domains_to_orbital_objects() -> None:
    scene = describe_dashboard_scene(
        {
            "schema": "dashboard_snapshot.v1",
            "generated_at": "2026-07-27T12:00:00+00:00",
            "overview": {"origin": "live", "core_state": "ready"},
            "domains": (
                {"id": "system", "label": "Rendszer", "origin": "live", "status": "ready", "details": {}},
                {"id": "security", "label": "Biztonság", "origin": "restricted", "status": "restricted", "details": {}},
                {"id": "storage", "label": "Tárhely", "origin": "live", "status": "available", "details": {}},
                {"id": "ai", "label": "AI providerek", "origin": "live", "status": "available", "details": {}},
            ),
        }
    )

    assert scene["schema"] == "dashboard_scene.v1"
    objects = scene["objects"]
    assert objects["earth"]["id"] == "system"
    assert objects["ring"]["origin"] == "restricted"
    assert objects["moon"]["label"] == "Tárhely"
    assert [satellite["id"] for satellite in objects["satellites"]][:2] == ["platform", "ai"]
    assert objects["satellites"][0]["origin"] == "unknown"
    assert objects["satellites"][1]["origin"] == "live"


def test_dashboard_scene_rejects_unverified_input_schema() -> None:
    with pytest.raises(ValueError, match="dashboard_snapshot.v1"):
        describe_dashboard_scene({"schema": "preview.v1", "domains": ()})
