"""Syntactic candidates with source spans."""
from Language.Contracts.pipeline import StageContract, StageName, StageResult, LanguageCandidate, LanguageStageAdapter

CONTRACT = StageContract(StageName.SYNTAX, (StageName.MORPHOLOGY,), 'Syntactic candidates with source spans')

__all__ = ["CONTRACT", "StageResult", "LanguageCandidate", "LanguageStageAdapter"]
