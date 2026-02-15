"""Task discovery and loading for the dm_control manipulation suite."""

from src.tasks.registry import list_all_tasks, list_tags, list_tasks_by_tag
from src.tasks.loader import load_task

__all__ = ["list_all_tasks", "list_tags", "list_tasks_by_tag", "load_task"]
