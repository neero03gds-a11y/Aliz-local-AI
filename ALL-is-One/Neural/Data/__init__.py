"""Domain boundary over Neural.planning; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Neural.planning import (
    DatasetReference,
    DatasetSplit,
)

__all__ = ['DatasetReference', 'DatasetSplit']
