"""Domain boundary over Core.working_memory; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.working_memory import (
    WorkingMemoryRole,
    WorkingMemoryItem,
    WorkingMemorySnapshot,
    WorkingMemoryService,
)

__all__ = ['WorkingMemoryRole', 'WorkingMemoryItem', 'WorkingMemorySnapshot', 'WorkingMemoryService']
