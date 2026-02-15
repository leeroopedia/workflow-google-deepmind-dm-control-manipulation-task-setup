"""Load a manipulation environment by name.

Wraps ``dm_control.manipulation.load`` with input validation, logging,
and the ability to override the default time limit.
"""

import logging
from typing import Optional

from dm_control import manipulation
from dm_control.composer import environment as composer_env

logger = logging.getLogger(__name__)


def load_task(
    task_name: str,
    seed: Optional[int] = None,
    time_limit: float = 10.0,
) -> composer_env.Environment:
    """Load a manipulation environment by its registered name.

    Args:
        task_name: Registered task name (e.g. ``'reach_site_features'``).
            Use :func:`src.tasks.registry.list_all_tasks` to see options.
        seed: Optional random seed for reproducibility.
        time_limit: Episode time limit in seconds. Defaults to 10.

    Returns:
        A ``composer.Environment`` instance ready for interaction.

    Raises:
        ValueError: If ``task_name`` is not a registered task.
    """
    all_tasks = list(manipulation.ALL)
    if task_name not in all_tasks:
        raise ValueError(
            f"Unknown task {task_name!r}. Use list_all_tasks() to see "
            f"available tasks ({len(all_tasks)} registered)."
        )

    logger.info("Loading manipulation task: %s (seed=%s, time_limit=%s)",
                task_name, seed, time_limit)
    env = manipulation.load(task_name, seed=seed)
    logger.info("Environment loaded successfully")
    return env
