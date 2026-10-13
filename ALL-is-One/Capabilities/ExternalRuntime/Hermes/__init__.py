"""Domain boundary over Capabilities.ExternalRuntime.disabled; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Capabilities.ExternalRuntime.disabled import (
    DisabledExternalRuntime,
    ExternalRuntimeDisabledError,
)

__all__ = ['DisabledExternalRuntime', 'ExternalRuntimeDisabledError']
