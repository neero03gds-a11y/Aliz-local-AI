"""Domain boundary over Core.experience_formation; authority remains in Core.

Reuses the existing implementation rather than duplicating its state.
"""

from Core.experience_formation import (
    ExperienceCandidateState,
    ExperienceCandidate,
    ExperienceFormationService,
)

__all__ = ['ExperienceCandidateState', 'ExperienceCandidate', 'ExperienceFormationService']
