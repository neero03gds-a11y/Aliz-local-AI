"""Domain boundary over Core.reflection_engine; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.reflection_engine import (
    ReflectionIssueKind,
    ReflectionStatus,
    ReflectionIssue,
    ReflectionReport,
    ReflectionEngine,
)

__all__ = ['ReflectionIssueKind', 'ReflectionStatus', 'ReflectionIssue', 'ReflectionReport', 'ReflectionEngine']
