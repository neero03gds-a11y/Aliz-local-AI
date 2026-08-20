import pytest

from Core.causal_reasoning import CausalClaim, CausalClaimStatus


def test_hypothesis_never_claims_confirmed_causality() -> None:
    claim = CausalClaim("c1", "event-a", "event-b", CausalClaimStatus.HYPOTHESIS, ("e1",), 0.6)
    assert claim.causality_confirmed is False
    assert claim.diagnostic()["execution_enabled"] is False


def test_confirmed_causality_requires_multiple_evidence_and_verification() -> None:
    with pytest.raises(ValueError, match="multiple evidence"):
        CausalClaim("c1", "a", "b", CausalClaimStatus.CONFIRMED, ("e1",), 0.9)
    claim = CausalClaim(
        "c1", "a", "b", CausalClaimStatus.CONFIRMED, ("e1", "e2"), 0.9, "verified-test:test-1"
    )
    assert claim.causality_confirmed is True


def test_causal_claim_rejects_self_causation_and_duplicate_evidence() -> None:
    with pytest.raises(ValueError, match="distinct"):
        CausalClaim("c", "same", "same", CausalClaimStatus.CORRELATED, ("e",), 0.5)
    with pytest.raises(ValueError, match="unique evidence"):
        CausalClaim("c", "a", "b", CausalClaimStatus.SUPPORTED, ("e", "e"), 0.5)
