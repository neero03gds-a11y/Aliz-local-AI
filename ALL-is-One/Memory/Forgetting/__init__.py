"""Domain interface over Memory.framework. No implicit loading or authority.

Shared implementation preserves one lifecycle/state rather than copied stores.
"""
from Memory.framework import ScopedMemoryStore, MemoryState

__all__ = ['ScopedMemoryStore', 'MemoryState']
