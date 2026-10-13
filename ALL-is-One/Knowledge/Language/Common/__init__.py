"""Domain interface over Knowledge.framework. No implicit loading or authority.

Shared implementation preserves one lifecycle/state rather than copied stores.
"""
from Knowledge.framework import Lexeme, Sense, SourceStamp, KnowledgeRegistry

__all__ = ['Lexeme', 'Sense', 'SourceStamp', 'KnowledgeRegistry']
