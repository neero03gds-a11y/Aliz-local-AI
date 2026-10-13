"""Domain boundary over Neural.runtime; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Neural.runtime import (
    NeuralRuntime,
    NeuralRuntimeDisabledError,
)

__all__ = ['NeuralRuntime', 'NeuralRuntimeDisabledError']
