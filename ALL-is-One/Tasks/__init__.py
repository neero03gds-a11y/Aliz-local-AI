"""Core-owned task lifecycle facade; task metadata is not execution authority."""
from Core.task_service import Task, TaskService, TaskStatus

__all__ = ["Task", "TaskService", "TaskStatus"]
