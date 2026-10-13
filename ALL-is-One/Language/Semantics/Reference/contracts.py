"""Context-bound referent candidates."""
from Language.Contracts.pipeline import StageContract, StageName, StageResult, LanguageCandidate, LanguageStageAdapter

CONTRACT = StageContract(StageName.REFERENCE, (StageName.SEMANTICS,), 'Context-bound referent candidates')

__all__ = ["CONTRACT", "StageResult", "LanguageCandidate", "LanguageStageAdapter"]
