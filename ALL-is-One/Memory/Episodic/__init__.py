"""Episodic memory through the shared, scope-checked lifecycle store."""
from Memory.contracts import MemoryKind
from Memory.framework import MemoryEntry, ScopedMemoryStore

KIND = MemoryKind.EPISODIC
__all__ = ["KIND", "MemoryEntry", "ScopedMemoryStore"]
