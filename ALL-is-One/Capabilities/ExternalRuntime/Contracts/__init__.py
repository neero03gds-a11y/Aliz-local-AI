"""Domain boundary over Capabilities.ExternalRuntime.planning; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Capabilities.ExternalRuntime.planning import (
    RuntimeScope,
    ExternalTaskPlan,
    RuntimeResultCandidate,
    ResultAssessment,
)

__all__ = ['RuntimeScope', 'ExternalTaskPlan', 'RuntimeResultCandidate', 'ResultAssessment']
