"""Sense candidates, not canonical concepts."""
from Language.Contracts.pipeline import StageContract, StageName, StageResult, LanguageCandidate, LanguageStageAdapter

CONTRACT = StageContract(StageName.SEMANTICS, (StageName.SYNTAX,), 'Sense candidates, not canonical concepts')

__all__ = ["CONTRACT", "StageResult", "LanguageCandidate", "LanguageStageAdapter"]
