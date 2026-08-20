import pytest

from Core.autobiographical_self import (
    AutobiographicalSelfService, SelfNarrativeDomain, SelfNarrativeEntry, SelfNarrativeTruth,
)


def test_autobiographical_self_separates_domains_and_provenance() -> None:
    entries = (
        SelfNarrativeEntry("self:technical", SelfNarrativeDomain.TECHNICAL, SelfNarrativeTruth.VERIFIED, "self.platform.macos", ("e1",), 1.0),
        SelfNarrativeEntry("self:competence", SelfNarrativeDomain.COMPETENCE, SelfNarrativeTruth.INFERRED, "self.skill.files", ("e2",), 0.5),
    )
    snapshot = AutobiographicalSelfService().snapshot(entries)
    assert snapshot.diagnostic()["identity_kernel_mutable"] is False
    assert snapshot.diagnostic()["canonical_write"] is False


def test_known_self_claim_requires_provenance() -> None:
    with pytest.raises(ValueError, match="requires provenance"):
        SelfNarrativeEntry("s", SelfNarrativeDomain.HISTORICAL, SelfNarrativeTruth.REPORTED, "key", (), 0.5)
