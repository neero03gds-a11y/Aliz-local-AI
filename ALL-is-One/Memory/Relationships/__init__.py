"""Relationships memory through the shared, scope-checked lifecycle store."""
from Memory.contracts import MemoryKind
from Memory.framework import MemoryEntry, ScopedMemoryStore

KIND = MemoryKind.RELATIONSHIP
__all__ = ["KIND", "MemoryEntry", "ScopedMemoryStore"]
