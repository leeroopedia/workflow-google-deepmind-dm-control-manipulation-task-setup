#!/usr/bin/env python3
"""Launch the interactive viewer for a manipulation task.

Opens a GUI window that lets you visualize the environment, perturb
the robot, and observe reward signals in real time. Requires a
display and an OpenGL-capable backend (glfw is recommended).

Usage:
    python scripts/visualize.py --task reach_site_features
    python scripts/visualize.py --task lift_brick_features
    python scripts/visualize.py --help
"""

import argparse
import functools
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.tasks import list_all_tasks, load_task
from src.utils import setup_rendering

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
        "--task", type=str, default=None,
        help="Task name to visualize. If omitted, a list is printed.",
    )
    parser.add_argument(
        "--rendering-backend", type=str, default=None,
        choices=["glfw", "egl", "osmesa"],
        help="OpenGL rendering backend (default: auto-detect).",
    )
    args = parser.parse_args()

    setup_rendering(args.rendering_backend)

    task_name = args.task
    if task_name is None:
        all_tasks = list_all_tasks()
        print("\nAvailable tasks:\n")
        for i, name in enumerate(all_tasks, 1):
            print(f"  {i:2d}. {name}")
        print()
        choice = input("Enter task name: ").strip()
        task_name = choice

    from dm_control import viewer

    logger.info("Launching viewer for task: %s", task_name)
    loader = functools.partial(load_task, task_name)
    viewer.launch(loader)


if __name__ == "__main__":
    main()
