"""Domain interface over Learning.framework. No implicit loading or authority.

Shared implementation preserves one lifecycle/state rather than copied stores.
"""
from Learning.framework import ValidationFinding, ValidationRun

__all__ = ['ValidationFinding', 'ValidationRun']
