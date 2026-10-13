"""Communicative intent, never authorization."""
from Language.Contracts.pipeline import StageContract, StageName, StageResult, LanguageCandidate, LanguageStageAdapter

CONTRACT = StageContract(StageName.INTENT, (StageName.SEMANTICS, StageName.REFERENCE), 'Communicative intent, never authorization')

__all__ = ["CONTRACT", "StageResult", "LanguageCandidate", "LanguageStageAdapter"]
