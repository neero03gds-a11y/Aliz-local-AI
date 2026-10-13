"""Domain boundary over Core.operation_contract; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.operation_contract import (
    OperationContractCatalog,
)

__all__ = ['OperationContractCatalog']
