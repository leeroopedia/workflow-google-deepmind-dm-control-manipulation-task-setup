"""Run manipulation episodes with a random or user-supplied policy.

Provides functions for executing the standard dm_env interaction loop
(reset → step → check termination) and collecting episode statistics.
"""

import logging
from typing import Callable, Dict, List, Optional

import dm_env
import numpy as np

logger = logging.getLogger(__name__)


def random_policy(action_spec: dm_env.specs.BoundedArray) -> np.ndarray:
    """Sample a uniformly random action within the action bounds.

    Args:
        action_spec: The environment's action specification.

    Returns:
        A numpy array of random actions.
    """
    return np.random.uniform(
        low=action_spec.minimum,
        high=action_spec.maximum,
        size=action_spec.shape,
    ).astype(action_spec.dtype)


def run_episode(
    env: dm_env.Environment,
    policy: Optional[Callable] = None,
) -> Dict[str, float]:
    """Run a single episode and return statistics.

    Args:
        env: A dm_env-compatible environment.
        policy: A callable ``(timestep) -> action``. If ``None``, a
            uniform random policy is used.

    Returns:
        Dictionary with keys ``total_reward``, ``num_steps``, and
        ``avg_reward``.
    """
    action_spec = env.action_spec()
    timestep = env.reset()

    total_reward = 0.0
    num_steps = 0

    while not timestep.last():
        if policy is not None:
            action = policy(timestep)
        else:
            action = random_policy(action_spec)
        timestep = env.step(action)
        total_reward += timestep.reward or 0.0
        num_steps += 1

    avg_reward = total_reward / max(num_steps, 1)
    return {
        "total_reward": total_reward,
        "num_steps": num_steps,
        "avg_reward": avg_reward,
    }


def run_episodes(
    env: dm_env.Environment,
    num_episodes: int = 5,
    policy: Optional[Callable] = None,
) -> List[Dict[str, float]]:
    """Run multiple episodes and collect statistics.

    Args:
        env: A dm_env-compatible environment.
        num_episodes: Number of episodes to run.
        policy: Optional policy callable. Defaults to random actions.

    Returns:
        List of per-episode statistic dictionaries.
    """
    results: List[Dict[str, float]] = []

    for i in range(num_episodes):
        logger.info("Episode %d/%d", i + 1, num_episodes)
        stats = run_episode(env, policy=policy)
        results.append(stats)
        logger.info(
            "  Steps: %d | Total reward: %.4f | Avg reward: %.4f",
            stats["num_steps"], stats["total_reward"], stats["avg_reward"],
        )

    total_rewards = [r["total_reward"] for r in results]
    logger.info(
        "Summary over %d episodes: mean_reward=%.4f, std=%.4f",
        num_episodes, np.mean(total_rewards), np.std(total_rewards),
    )
    return results
