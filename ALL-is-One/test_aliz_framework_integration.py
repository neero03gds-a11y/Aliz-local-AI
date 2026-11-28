"""Full lifecycle/authority integration against synthetic local fixtures."""
from dataclasses import replace
from datetime import datetime, timezone
from hashlib import sha256
import json

import pytest

from Core.core import Core
from Core.Identity.identity import IdentityRegistry
from Core.user_interaction import UserInteractionKind, UserInteractionRequest
from Governance.constitution import ConstitutionTrustBinding
from Identity import CoreIdentity, FundamentalIdentity, InstanceIdentity, OwnerRelationshipIdentity, EvolvingSelf, PresentationPersonality
from test_aliz_domain_scaffold import constitution, runtime


def configured_core(tmp_path):
    path = constitution(tmp_path)
    owner = IdentityRegistry.initialize_owner("Fixture owner")
    digest = sha256(path.read_bytes()).hexdigest()
    identity = CoreIdentity(
        FundamentalIdentity("all-is-one", "constitution", "1.0", digest),
        InstanceIdentity("fixture-instance", datetime(2026, 10, 8, tzinfo=timezone.utc), "fixture-creation"),
        OwnerRelationshipIdentity(owner.owner.id, "fixture-owner-binding"), EvolvingSelf(),
        PresentationPersonality("Alíz fixture", "hu"),
    )
    binding = ConstitutionTrustBinding("fixture-binding", "constitution", "1.0", digest,
        owner.owner.id, "fixture-authority", "fixture-reviewed-anchor")
    return Core(path, identity_registry=owner, aliz_identity=identity, aliz_constitution_binding=binding), path


def test_composition_starts_all_frameworks_with_exact_identity_binding(tmp_path):
    core, _ = configured_core(tmp_path)
    core.start(runtime())
    snap = core.aliz_domain_snapshot
    assert snap.identity["configured"] and not snap.identity["restricted"]
    assert not snap.governance["restricted"]
    json.dumps(dict(snap.diagnostic()))
    assert snap.preparation["neural"]["data_loaded"] is False
    assert snap.preparation["external"]["execution_enabled"] is False
    core.stop()
    snap = core.aliz_domain_snapshot
    assert snap.identity["restricted"] and snap.governance["restricted"]
    core.start(runtime())
    assert not core.aliz_domain_snapshot.identity["restricted"]
    core.stop()


def test_new_pipeline_runs_without_claiming_semantic_understanding(tmp_path):
    core = Core(constitution(tmp_path))
    core.start(runtime())
    response = core.handle_user_interaction(UserInteractionRequest(
        UserInteractionKind.MESSAGE, user_text="  A\u0301rvíztűrő kérdés.  ", source="fixture"))
    diag = response.diagnostic["aliz_language"]
    assert diag["pipeline"]["normalization_changed"]
    assert diag["pipeline"]["semantic_understanding_verified"] is False
    assert diag["pipeline"]["actionable"] is False
    assert diag["surface_verification"]["verdict"] == "exact_surface_match"
    assert diag["surface_verification"]["semantics_verified"] is False
    assert "Árvíztűrő" not in json.dumps(dict(diag), ensure_ascii=False)
    assert core.records.query(None) == ()
    core.stop()


def test_guard_blocks_token_consumption_after_tamper_and_latches(tmp_path):
    core, path = configured_core(tmp_path)
    original = path.read_bytes()
    core.start(runtime())
    # Missing tokens remain rejected normally; the guard does not issue any.
    assert core.consume_approved_action("missing").status.value == "not_found"
    path.write_bytes(original + b"\nchanged")
    with pytest.raises(RuntimeError, match=r"(?i)guard(?: dog)? is restricted"):
        core.consume_approved_action("missing")
    path.write_bytes(original)
    with pytest.raises(RuntimeError, match=r"(?i)guard(?: dog)? is restricted"):
        core.consume_approved_action("missing")
    core.stop()
    with pytest.raises(RuntimeError, match="did not verify"):
        core.start(runtime())
    assert core.aliz_domain_snapshot.state.value == "stopped"


def test_no_implicit_trust_anchor_or_own_neural_activation(tmp_path):
    core = Core(constitution(tmp_path))
    core.start(runtime())
    snap = core.aliz_domain_snapshot
    assert snap.identity["configured"] is False
    assert snap.governance["constitution"]["status"] == "unbound"
    assert snap.governance["constitution"]["signature_verified"] is False
    assert snap.neural["inference_enabled"] is False
    core.stop()


def test_core_stop_cannot_overtake_an_approved_learning_write(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event
    from types import SimpleNamespace
    entered, release, stop_entered = Event(), Event(), Event()
    core = Core(constitution(tmp_path)); core.start(runtime())
    result = object()
    def write(*args, **kwargs):
        entered.set()
        assert release.wait(5)
        return result
    def stop():
        stop_entered.set()
        core.stop()
    core._learning_writes = SimpleNamespace(write=write)
    with ThreadPoolExecutor(max_workers=2) as workers:
        writing = workers.submit(core.write_approved_learning, object(), object(), target=object())
        try:
            assert entered.wait(5)
            stopping = workers.submit(stop)
            assert stop_entered.wait(5)
            assert not stopping.done()
        finally:
            release.set()
        assert writing.result(timeout=5) is result
        stopping.result(timeout=5)


def test_workspace_binds_current_owner_and_rechecks_device_and_lifecycle(tmp_path):
    from Core.Identity.identity import AuthenticationContext, AssuranceLevel
    from Core.Identity.security import SecurityFoundation
    owners = IdentityRegistry.initialize_owner("Owner")
    security = SecurityFoundation.initialize(owners.owner.id)
    security.register_device("macos:fixture")
    core = Core(constitution(tmp_path), identity_registry=owners, security_foundation=security)
    core.start(runtime())
    auth = AuthenticationContext(owners.owner.id, AssuranceLevel.HIGH, "macos:fixture")
    workspace = core.aliz_workspace(auth, project_id="project")
    assert workspace.query_knowledge() == ()
    with pytest.raises(PermissionError):
        core.aliz_workspace(replace(auth, identity_id="foreign"))
    with pytest.raises(PermissionError):
        core.aliz_workspace(replace(auth, assurance=AssuranceLevel.LOW))
    security.revoke_device("macos:fixture", "fixture-revocation")
    with pytest.raises(PermissionError):
        workspace.export_state("memory")
    core.stop()
    with pytest.raises(RuntimeError, match="READY Core"):
        workspace.query_knowledge()
