#!/usr/bin/env python3
"""Run a dm_control manipulation task end-to-end.

This is the main entry point. It discovers available tasks, loads an
environment, inspects the robot configuration, and runs episodes with
a random policy.

Usage:
    python scripts/run_task.py
    python scripts/run_task.py --config config/default.yaml
    python scripts/run_task.py --task reach_site_features --episodes 10
    python scripts/run_task.py --task lift_brick_features --seed 42
    python scripts/run_task.py --help
"""

import argparse
import logging
import sys
from pathlib import Path

# Allow running from the repo root without installing.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.tasks import list_all_tasks, load_task
from src.robot import inspect_robot
from src.environment import run_episodes
from src.utils import load_config, setup_rendering

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--config", type=str, default=None,
        help="Path to a YAML configuration file (default: built-in defaults).",
    )
    parser.add_argument(
        "--task", type=str, default=None,
        help="Task name, e.g. 'reach_site_features'. Overrides config.",
    )
    parser.add_argument(
        "--seed", type=int, default=None,
        help="Random seed for reproducibility. Overrides config.",
    )
    parser.add_argument(
        "--episodes", type=int, default=None,
        help="Number of episodes to run. Overrides config.",
    )
    parser.add_argument(
        "--rendering-backend", type=str, default=None,
        choices=["glfw", "egl", "osmesa", "disabled"],
        help="OpenGL rendering backend. Overrides config.",
    )
    parser.add_argument(
        "--list-tasks", action="store_true",
        help="List all available tasks and exit.",
    )
    args = parser.parse_args()

    # Load configuration (CLI flags override config file values).
    cfg = load_config(args.config)
    log_level = cfg.get("logging", {}).get("level", "INFO")
    logging.getLogger().setLevel(getattr(logging, log_level, logging.INFO))

    # List tasks and exit if requested.
    if args.list_tasks:
        tasks = list_all_tasks()
        print(f"\nAvailable manipulation tasks ({len(tasks)}):\n")
        for name in tasks:
            print(f"  {name}")
        print()
        return

    # Apply CLI overrides.
    task_name = args.task or cfg["task"]["name"]
    seed = args.seed if args.seed is not None else cfg["task"].get("seed")
    num_episodes = args.episodes or cfg["episode"]["num_episodes"]
    backend = args.rendering_backend or cfg["rendering"].get("backend")

    # Step 1: Configure rendering.
    setup_rendering(backend)

    # Step 2: Discover tasks (logged for informational purposes).
    all_tasks = list_all_tasks()
    logger.info("Registry contains %d manipulation tasks", len(all_tasks))

    # Step 3: Load the environment.
    env = load_task(task_name, seed=seed)

    # Step 4: Inspect robot configuration.
    robot_info = inspect_robot(env)
    logger.info("Robot action shape: %s", robot_info["action_shape"])

    # Step 5: Run episodes.
    results = run_episodes(env, num_episodes=num_episodes)

    # Print summary table.
    print("\n" + "=" * 60)
    print(f"Task: {task_name}")
    print(f"{'Episode':>8}  {'Steps':>6}  {'Total Reward':>13}  {'Avg Reward':>11}")
    print("-" * 60)
    for i, r in enumerate(results, 1):
        print(f"{i:>8}  {r['num_steps']:>6}  {r['total_reward']:>13.4f}  {r['avg_reward']:>11.4f}")
    print("=" * 60)

    env.close()
    logger.info("Done.")


if __name__ == "__main__":
    main()
