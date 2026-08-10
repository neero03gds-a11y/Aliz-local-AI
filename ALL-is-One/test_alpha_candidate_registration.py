from __future__ import annotations

import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path


def _module(project_root: Path):
    path = project_root / "Distribution" / "Developer-Alpha" / "register_candidate.py"
    spec = spec_from_file_location("alpha_candidate_registration", path)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_registration_preview_is_read_only(monkeypatch, tmp_path: Path) -> None:
    module = _module(Path(__file__).resolve().parents[1])
    distribution = tmp_path / "candidate"
    distribution.mkdir()
    digest = "a" * 64
    (distribution / "build-metadata.json").write_text(
        json.dumps(
            {
                "schema": "all_is_one_developer_alpha_build.v1",
                "build_identity": "alpha-preview",
                "integrity_manifest_sha256": digest,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(
        module,
        "_preflight_module",
        lambda: type(
            "Preflight",
            (),
            {
                "candidate_preflight": staticmethod(
                    lambda *_args, **_kwargs: {
                        "schema": "developer_alpha_candidate_preflight.v1",
                        "preflight_ready": True,
                        "build_identity": "alpha-preview",
                    }
                )
            },
        ),
    )
    state_file = tmp_path / "state" / "channels.json"

    report = module.prepare_candidate_registration(
        tmp_path, distribution, state_file, apply=False
    )

    assert report["status"] == "preview"
    assert report["applied"] is False
    assert report["proposal"]["integrity_manifest_sha256"] == digest
    assert state_file.exists() is False


def test_registration_apply_persists_only_verified_candidate(monkeypatch, tmp_path: Path) -> None:
    module = _module(Path(__file__).resolve().parents[1])
    distribution = tmp_path / "candidate"
    distribution.mkdir()
    integrity = distribution / "integrity_manifest.json"
    integrity.write_text("{}", encoding="utf-8")
    digest = hashlib.sha256(integrity.read_bytes()).hexdigest()
    (distribution / "build-metadata.json").write_text(
        json.dumps(
            {
                "schema": "all_is_one_developer_alpha_build.v1",
                "build_identity": "alpha-applied",
                "integrity_manifest_sha256": digest,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(
        module,
        "_preflight_module",
        lambda: type(
            "Preflight",
            (),
            {
                "candidate_preflight": staticmethod(
                    lambda *_args, **_kwargs: {
                        "schema": "developer_alpha_candidate_preflight.v1",
                        "preflight_ready": True,
                        "build_identity": "alpha-applied",
                    }
                )
            },
        ),
    )
    state_file = tmp_path / "channels.json"

    report = module.prepare_candidate_registration(
        tmp_path, distribution, state_file, apply=True
    )

    assert report["status"] == "registered"
    assert report["applied"] is True
    persisted = json.loads(state_file.read_text(encoding="utf-8"))
    assert persisted["channels"]["alpha-candidate"]["build_identity"] == "alpha-applied"
    assert "alpha-current" not in persisted["channels"]


def test_registration_stays_blocked_when_preflight_fails(monkeypatch, tmp_path: Path) -> None:
    module = _module(Path(__file__).resolve().parents[1])
    monkeypatch.setattr(
        module,
        "_preflight_module",
        lambda: type(
            "Preflight",
            (),
            {
                "candidate_preflight": staticmethod(
                    lambda *_args, **_kwargs: {
                        "schema": "developer_alpha_candidate_preflight.v1",
                        "preflight_ready": False,
                        "build_identity": None,
                    }
                )
            },
        ),
    )
    state_file = tmp_path / "channels.json"

    report = module.prepare_candidate_registration(
        tmp_path, tmp_path / "missing", state_file, apply=True
    )

    assert report["status"] == "blocked"
    assert state_file.exists() is False
