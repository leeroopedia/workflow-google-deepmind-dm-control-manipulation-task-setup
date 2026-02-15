"""Discover available manipulation tasks from the dm_control registry.

The manipulation suite registers tasks at import time. This module
provides convenience wrappers around the registry queries for listing
all task names, available tags, and filtering tasks by tag.
"""

import logging
from typing import List, Set

from dm_control import manipulation

logger = logging.getLogger(__name__)


def list_all_tasks() -> List[str]:
    """Return a sorted list of all registered manipulation task names.

    Returns:
        Sorted list of task name strings such as 'reach_site_features',
        'lift_brick_vision', etc.
    """
    tasks = sorted(manipulation.ALL)
    logger.debug("Found %d registered manipulation tasks", len(tasks))
    return tasks


def list_tags() -> Set[str]:
    """Return the set of tags used to categorise tasks.

    Common tags include 'features', 'vision', and 'easy'.

    Returns:
        Set of tag strings.
    """
    return set(manipulation.TAGS)


def list_tasks_by_tag(tag: str) -> List[str]:
    """Return task names that match a given tag.

    Args:
        tag: A tag string such as 'features', 'vision', or 'easy'.

    Returns:
        Sorted list of matching task name strings.

    Raises:
        ValueError: If the tag is not recognised.
    """
    available_tags = list_tags()
    if tag not in available_tags:
        raise ValueError(
            f"Unknown tag {tag!r}. Available tags: {sorted(available_tags)}"
        )
    return sorted(manipulation.get_environments_by_tag(tag))
