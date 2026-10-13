"""Optional future neural contributions use the same non-authoritative stage API."""
from Language.Contracts.pipeline import LanguageCandidate, LanguageStageAdapter, ProcessingStatus, StageResult

DEFAULT_STATUS = ProcessingStatus.UNAVAILABLE
DEFAULT_REASON = 'awaiting_knowledge_or_provider'
# No loader, training data, model inference or provider invocation is installed.
__all__ = ['LanguageCandidate', 'LanguageStageAdapter', 'StageResult', 'DEFAULT_STATUS', 'DEFAULT_REASON']
