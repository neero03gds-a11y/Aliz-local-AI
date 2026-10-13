"""Domain boundary over Core.goal_model; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.goal_model import (
    GoalAuthority,
    GoalStatus,
    CognitiveGoal,
    GoalSnapshot,
    GoalModelService,
)

__all__ = ['GoalAuthority', 'GoalStatus', 'CognitiveGoal', 'GoalSnapshot', 'GoalModelService']
