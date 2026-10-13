"""Domain boundary over Core.causal_reasoning; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.causal_reasoning import (
    CausalClaimStatus,
    CausalClaim,
)

__all__ = ['CausalClaimStatus', 'CausalClaim']
