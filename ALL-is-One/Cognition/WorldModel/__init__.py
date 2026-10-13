"""Domain boundary over Core.world_model; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.world_model import (
    WorldTruthStatus,
    WorldEntity,
    WorldRelation,
    WorldModelSnapshot,
    WorldModelService,
)

__all__ = ['WorldTruthStatus', 'WorldEntity', 'WorldRelation', 'WorldModelSnapshot', 'WorldModelService']
