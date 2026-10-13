"""Read-only file supervision; authority and recovery remain with Core."""
from .watchdog import GuardDog, GuardDogSnapshot

__all__ = ['GuardDog', 'GuardDogSnapshot']
