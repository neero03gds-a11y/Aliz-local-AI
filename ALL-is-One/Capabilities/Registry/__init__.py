"""Domain boundary over Core.capability_registry; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.capability_registry import (
    Capability,
    CapabilityRegistry,
)

__all__ = ['Capability', 'CapabilityRegistry']
