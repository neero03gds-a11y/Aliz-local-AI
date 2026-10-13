"""Domain interface over Knowledge.state. No implicit loading or authority.

Shared implementation preserves one lifecycle/state rather than copied stores.
"""
from Knowledge.state import StoragePort, envelope, unpack

__all__ = ['StoragePort', 'envelope', 'unpack']
