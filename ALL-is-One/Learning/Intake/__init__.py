"""Domain interface over Knowledge.framework. No implicit loading or authority.

Shared implementation preserves one lifecycle/state rather than copied stores.
"""
from Knowledge.framework import KnowledgeCandidate, KnowledgeRegistry, CandidateState

__all__ = ['KnowledgeCandidate', 'KnowledgeRegistry', 'CandidateState']
