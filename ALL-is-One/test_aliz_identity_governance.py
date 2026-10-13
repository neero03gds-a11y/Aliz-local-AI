"""Synthetic contract tests: no real trust anchor, installation, training or network."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
from hashlib import sha256
import pytest
from Identity import CoreIdentity, EvolvingSelf, FundamentalIdentity, IdentityDomain, InstanceIdentity, OwnerRelationshipIdentity, PresentationPersonality
from Governance import ConstitutionGuard, ConstitutionGuardStatus, ConstitutionTrustBinding, GovernanceDomain, LicenseGrant, ResourceDependency, ResourceKey, ResourceKind, ResourceRegistry, ResourceReview, ResourceSpec, ResourceState, ResourceUse

BODY = b"Synthetic constitution v1: caller governance owns authorization."
OWNER = "fixture-owner"
def digest(value): return sha256(value).hexdigest()
def identity():
    return CoreIdentity(FundamentalIdentity("all-is-one", "constitution", "1", digest(BODY), ("owner-control",)),
        InstanceIdentity("fixture-instance", datetime(2026, 10, 8, tzinfo=timezone.utc), "fixture:creation"),
        OwnerRelationshipIdentity(OWNER, "fixture:binding"), EvolvingSelf(history_references=("fixture:birth",)),
        PresentationPersonality("Test instance", "hu", ("concise",)))
def binding():
    return ConstitutionTrustBinding("fixture:binding", "constitution", "1", digest(BODY), OWNER, "fixture:core-authority", "fixture:root-review")
def configure(domain, value):
    return domain.configure(value, owner_id=OWNER, constitution_version="1", constitution_digest=digest(BODY), authority_reference="fixture:core-binding")
def ready_governance():
    domain = GovernanceDomain(); domain.configure(binding=binding()); domain.start()
    domain.verify_constitution(BODY, version="1", owner_id=OWNER)
    return domain

def spec(name, content, *, license=None, dependencies=(), kind=ResourceKind.DATA, uses=(ResourceUse.READ,)):
    return ResourceSpec(ResourceKey(name, "1"), kind, "fixture:" + name, digest(content), uses, license, dependencies)
def review(value, uses=None, owner=OWNER):
    return ResourceReview(value.reference, uses or value.allowed_uses, owner, "fixture:review:" + value.key.resource_id, ("fixture:evidence",))
def license_spec(): return spec("license", b"terms", kind=ResourceKind.LICENSE)
def active_license(registry):
    value = license_spec(); registry.discover(value); registry.stage(value.key, content=b"terms")
    registry.validate(value.key, review=review(value)); registry.activate(value.key)
    return value
def grant(value, license, uses=None):
    return LicenseGrant(value.reference, license.reference, uses or value.allowed_uses, OWNER, "fixture:license-review", ("fixture:license-evidence",))
def validated(registry, value, content, license):
    registry.discover(value); registry.stage(value.key, content=content); registry.register_license(grant(value, license))
    registry.validate(value.key, review=review(value))
def active(registry, value, content, license):
    validated(registry, value, content, license)
    return registry.activate(value.key)


def test_immutable_five_layer_roundtrip_has_provider_independent_root():
    value = identity(); restored = CoreIdentity.from_json(value.to_json())
    assert restored == value and restored.content_digest == value.content_digest
    assert restored.continuity_digest == value.continuity_digest
    assert "provider" not in value.to_json()
    exported = value.to_dict(); exported["presentation"]["style_preferences"].append("mutated")
    assert value.presentation.style_preferences == ("concise",)
    with pytest.raises(FrozenInstanceError): value.presentation.display_name = "changed"


@pytest.mark.parametrize("change", [
    lambda x: x.update(schema_version=99), lambda x: x.update(schema_version=True),
    lambda x: x.update(provider_id="unexpected"),
    lambda x: x["instance"].update(created_at="2026-10-08T00:00:00"),
    lambda x: x["fundamental"].update(constitution_digest="bad-hash"),
    lambda x: x["evolving"].update(history_references="not-an-array"),
])
def test_identity_rejects_ambiguous_schema_or_invalid_layer(change):
    payload = identity().to_dict(); change(payload)
    with pytest.raises((TypeError, ValueError)): CoreIdentity.from_dict(payload)


def test_identity_rejects_duplicate_json_fields():
    with pytest.raises(ValueError, match="Duplicate"):
        CoreIdentity.from_json('{"schema_version": 1, "schema_version": 2}')


def test_identity_binding_crosschecks_core_values_without_authentication_claim():
    domain = IdentityDomain(); assert domain.start().restricted
    value = identity(); assert not configure(domain, value).restricted
    assert domain.snapshot.diagnostic()["grants_authority"] is False
    with pytest.raises(ValueError, match="match"):
        domain.configure(value, owner_id="other", constitution_version="1", constitution_digest=digest(BODY), authority_reference="fixture:authority")
    assert domain.snapshot.restricted and domain.identity == value


def test_identity_reviewed_revision_preserves_root_and_rejects_authority_changes():
    domain = IdentityDomain(); domain.start(); value = identity(); configure(domain, value)
    changed = replace(value, revision=2, presentation=PresentationPersonality("Renamed", "en"),
        evolving=EvolvingSelf(2, ("fixture:birth", "fixture:reviewed-change")))
    domain.revise(changed, review_reference="fixture:rename-review")
    assert domain.identity.continuity_digest == value.continuity_digest
    assert domain.identity.content_digest != value.content_digest
    for invalid in (replace(changed, revision=4),
        replace(changed, revision=3, fundamental=replace(changed.fundamental, constitution_version="2")),
        replace(changed, revision=3, owner_relationship=OwnerRelationshipIdentity("other", "other-binding")),
        replace(changed, revision=3, evolving=EvolvingSelf(2, ("changed-without-revision",)))):
        with pytest.raises(ValueError): domain.revise(invalid, review_reference="fixture:review")
    assert domain.identity == changed
    with pytest.raises(ValueError, match="reused"):
        domain.revise(replace(changed, revision=3), review_reference="fixture:rename-review")


def test_identity_stop_restart_rebind_and_implicit_replacement_boundary():
    domain = IdentityDomain(); domain.start(); value = identity(); configure(domain, value)
    assert domain.stop().restricted and domain.start().restricted
    with pytest.raises(RuntimeError): domain.revise(replace(value, revision=2), review_reference="fixture:review")
    configure(domain, value)
    with pytest.raises(ValueError): configure(domain, replace(value, instance=replace(value.instance, instance_id="other")))
    assert domain.identity == value and domain.snapshot.restricted


def test_unbound_guard_does_not_trust_observed_bytes_automatically():
    result = ConstitutionGuard().verify(BODY, version="1", owner_id=OWNER)
    assert result.status is ConstitutionGuardStatus.UNBOUND and result.restricted
    assert result.diagnostic()["signature_verified"] is False
    assert result.diagnostic()["continuous_monitoring"] is False


@pytest.mark.parametrize("content,version,owner", [(b"changed", "1", OWNER), (BODY, "2", OWNER), (BODY, "1", "other")])
def test_constitution_tamper_latches_until_explicit_known_good_recovery(content, version, owner):
    guard = ConstitutionGuard(); guard.bind(binding())
    assert not guard.verify(BODY, version="1", owner_id=OWNER).restricted
    assert guard.verify(content, version=version, owner_id=owner).recovery_required
    guard.bind(binding()); guard.invalidate("restart")
    assert guard.verify(BODY, version="1", owner_id=OWNER).restricted
    assert guard.recover(b"still-bad", version="1", owner_id=OWNER, recovery_reference="fixture:bad-recovery").restricted
    restored = guard.recover(BODY, version="1", owner_id=OWNER, recovery_reference="fixture:authorized-recovery")
    assert not restored.restricted and restored.recovery_reference == "fixture:authorized-recovery"
    assert restored.diagnostic()["authenticates_owner"] is False


def test_guard_rejects_implicit_new_trust_root_and_invalid_bytes_restrict():
    guard = ConstitutionGuard(); guard.bind(binding()); guard.verify(BODY, version="1", owner_id=OWNER)
    with pytest.raises(ValueError): guard.bind(replace(binding(), sha256_digest=digest(b"new")))
    with pytest.raises(TypeError): guard.verify("wrong-type", version="1", owner_id=OWNER)
    assert guard.snapshot.restricted
    with pytest.raises(ValueError): guard.recover(BODY, version="1", owner_id=OWNER, recovery_reference="")
    assert guard.snapshot.recovery_required


def test_governance_restart_and_read_failure_need_fresh_evidence():
    domain = ready_governance(); assert not domain.snapshot.restricted
    domain.stop(); assert domain.start().restricted
    domain.verify_constitution(BODY, version="1", owner_id=OWNER); assert not domain.snapshot.restricted
    domain.mark_constitution_unavailable("fixture:read-failed")
    assert domain.verify_constitution(BODY, version="1", owner_id=OWNER).restricted
    assert domain.snapshot.diagnostic()["execution_enabled"] is False
    assert domain.snapshot.diagnostic()["training_enabled"] is False


def test_resource_lifecycle_requires_bytes_exact_license_and_scoped_review():
    registry = ResourceRegistry(); license = active_license(registry)
    value = spec("data", b"sample", license=license.reference, uses=(ResourceUse.READ, ResourceUse.TRAINING))
    registry.discover(value)
    with pytest.raises(ValueError): registry.activate(value.key)
    registry.stage(value.key, content=b"sample")
    with pytest.raises(ValueError): registry.validate(value.key, review=review(value))
    registry.register_license(grant(value, license, (ResourceUse.READ,)))
    with pytest.raises(ValueError): registry.validate(value.key, review=review(value))
    registry.validate(value.key, review=review(value, (ResourceUse.READ,))); record = registry.activate(value.key)
    assert registry.can_use(value.key, ResourceUse.READ)
    assert not registry.can_use(value.key, ResourceUse.TRAINING)
    assert all(record.diagnostic()[key] is False for key in ("installed", "signature_verified", "grants_authority"))


def test_hash_mismatch_revokes_source_and_transitive_discovered_dependents():
    registry = ResourceRegistry(); license = active_license(registry)
    source = spec("source", b"source", license=license.reference)
    child = spec("child", b"child", license=license.reference, dependencies=(source.reference,))
    grandchild = spec("grandchild", b"grandchild", license=license.reference, dependencies=(child.reference,))
    for value in (source, child, grandchild): registry.discover(value)
    with pytest.raises(ValueError, match="manifest"): registry.stage(source.key, content=b"tampered")
    assert all(registry.get(value.key).state is ResourceState.REVOKED for value in (source, child, grandchild))
    assert registry.get(license.key).state is ResourceState.ACTIVE


def test_revocation_propagates_through_active_dependencies_and_is_terminal():
    registry = ResourceRegistry(); license = active_license(registry)
    source = spec("source", b"source", license=license.reference)
    child = spec("child", b"child", license=license.reference, dependencies=(source.reference,))
    grandchild = spec("grandchild", b"grandchild", license=license.reference, dependencies=(child.reference,))
    for value, content in ((source, b"source"), (child, b"child"), (grandchild, b"grandchild")): active(registry, value, content, license)
    assert registry.can_use(grandchild.key, ResourceUse.READ)
    changed = registry.revoke(source.key, reason="fixture:source-revoked")
    assert {value.spec.key for value in changed} == {source.key, child.key, grandchild.key}
    assert not registry.can_use(grandchild.key, ResourceUse.READ)
    with pytest.raises(ValueError): registry.activate(source.key)
    with pytest.raises(ValueError): registry.discover(source)


@pytest.mark.parametrize("revoke_artifact", [True, False])
def test_license_artifact_or_grant_revocation_disables_resource(revoke_artifact):
    registry = ResourceRegistry(); license = active_license(registry)
    value = spec("data", b"data", license=license.reference); active(registry, value, b"data", license)
    if revoke_artifact: registry.revoke(license.key, reason="fixture:license-revoked")
    else: registry.revoke_license(value.key, reason="fixture:grant-revoked")
    assert registry.get(value.key).state is ResourceState.REVOKED
    assert not registry.can_use(value.key, ResourceUse.READ)
    with pytest.raises(ValueError): registry.register_license(grant(value, license))


@pytest.mark.parametrize("missing", [False, True])
def test_missing_or_wrong_hash_dependency_blocks_validated_resource_activation(missing):
    registry = ResourceRegistry(); license = active_license(registry)
    source = spec("source", b"source", license=license.reference)
    if not missing: active(registry, source, b"source", license)
    dependency = source.reference if missing else ResourceDependency(source.key, digest(b"wrong"))
    value = spec("child", b"child", license=license.reference, dependencies=(dependency,))
    validated(registry, value, b"child", license)
    with pytest.raises((ValueError, KeyError)): registry.activate(value.key)
    assert registry.get(value.key).state is ResourceState.VALIDATED
    assert not registry.can_use(value.key, ResourceUse.READ)


def test_late_dependency_cycle_has_no_partial_registration():
    registry = ResourceRegistry(); license = active_license(registry)
    a = spec("a", b"a", license=license.reference, dependencies=(ResourceDependency(ResourceKey("b", "1"), digest(b"b")),))
    b = spec("b", b"b", license=license.reference, dependencies=(a.reference,))
    registry.discover(a)
    with pytest.raises(ValueError, match="cycle"): registry.discover(b)
    with pytest.raises(KeyError): registry.get(b.key)


def test_resource_schema_cannot_smuggle_mutable_scopes_or_executable_license():
    with pytest.raises(ValueError): spec("license", b"code", kind=ResourceKind.LICENSE, uses=(ResourceUse.RUNTIME_EXECUTION,))
    with pytest.raises(ValueError): spec("model", b"weights", uses=(ResourceUse.INFERENCE,))
    with pytest.raises(ValueError): spec("license", b"terms", kind=ResourceKind.LICENSE, uses=[ResourceUse.READ])


def test_review_cannot_change_target_or_escalate_scope():
    registry = ResourceRegistry(); license = active_license(registry); value = spec("data", b"data", license=license.reference)
    registry.discover(value); registry.stage(value.key, content=b"data"); registry.register_license(grant(value, license))
    with pytest.raises(ValueError): registry.validate(value.key, review=replace(review(value), resource=ResourceDependency(value.key, digest(b"other"))))
    with pytest.raises(ValueError): registry.validate(value.key, review=review(value, (ResourceUse.TRAINING,)))
    assert registry.get(value.key).state is ResourceState.STAGED


def test_facade_requires_guard_and_bound_owner_review_but_allows_restricted_revoke():
    domain = GovernanceDomain(); license = license_spec()
    with pytest.raises(RuntimeError): domain.discover_resource(license)
    domain.start(); domain.discover_resource(license); domain.stage_resource(license.key, content=b"terms")
    with pytest.raises(RuntimeError): domain.validate_resource(license.key, review=review(license))
    domain.configure(binding=binding()); domain.verify_constitution(BODY, version="1", owner_id=OWNER)
    with pytest.raises(ValueError): domain.validate_resource(license.key, review=review(license, owner="other"))
    domain.validate_resource(license.key, review=review(license)); domain.activate_resource(license.key)
    assert domain.can_use_resource(license.key, ResourceUse.READ)
    domain.verify_constitution(b"tampered", version="1", owner_id=OWNER)
    assert not domain.can_use_resource(license.key, ResourceUse.READ)
    assert domain.revoke_resource(license.key, reason="fixture:restricted-revoke")


def test_concurrent_activation_has_exactly_one_transition():
    registry = ResourceRegistry(); license = active_license(registry); value = spec("data", b"data", license=license.reference)
    validated(registry, value, b"data", license)
    def attempt(_):
        try: return registry.activate(value.key).state
        except ValueError: return None
    with ThreadPoolExecutor(max_workers=4) as executor: results = list(executor.map(attempt, range(12)))
    assert results.count(ResourceState.ACTIVE) == 1
    assert registry.get(value.key).revision == 4
    assert registry.get(value.key).diagnostic()["imported"] is False


def test_security_target_path_reexports_same_guard():
    from Security.ConstitutionGuard import ConstitutionGuard as TargetGuard
    assert TargetGuard is ConstitutionGuard
