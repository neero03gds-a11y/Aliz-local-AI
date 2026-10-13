"""Stable authority boundary; implementations remain in their tested modules.

Language, knowledge and runtime adapters may propose data. Only the existing
Core policy/evaluation/authorization pipeline can issue execution authority.
This namespace does not instantiate another Core or bypass its lifecycle.
"""
from Core.action_authorization import ApprovedActionService
from Core.operation_contract import OperationContractCatalog
from Core.Identity.identity import AuthorizationEvaluator, IdentityRegistry

__all__ = ["ApprovedActionService", "OperationContractCatalog", "AuthorizationEvaluator", "IdentityRegistry"]
