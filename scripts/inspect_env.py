#!/usr/bin/env python3
"""Inspect a manipulation environment's action/observation spaces.

Loads a task and prints detailed information about the robot
configuration including action bounds, observation shapes, and
available camera views.

Usage:
    python scripts/inspect_env.py --task reach_site_features
    python scripts/inspect_env.py --task lift_brick_features
    python scripts/inspect_env.py --help
"""

import argparse
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.tasks import load_task
from src.robot import inspect_robot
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
        "--task", type=str, required=True,
        help="Task name to inspect (e.g. 'reach_site_features').",
    )
    parser.add_argument(
        "--rendering-backend", type=str, default=None,
        choices=["glfw", "egl", "osmesa", "disabled"],
        help="OpenGL rendering backend.",
    )
    args = parser.parse_args()

    setup_rendering(args.rendering_backend)

    env = load_task(args.task)
    info = inspect_robot(env)

    print(f"\n{'=' * 60}")
    print(f"Environment: {args.task}")
    print(f"{'=' * 60}\n")

    print("Action Spec:")
    action = info["action_spec"]
    print(f"  Shape: {action['shape']}")
    print(f"  Dtype: {action['dtype']}")
    print(f"  Min:   {action['minimum']}")
    print(f"  Max:   {action['maximum']}")

    print(f"\nObservation Spec ({len(info['obs_keys'])} keys):")
    for key, spec in info["observation_spec"].items():
        print(f"  {key:40s}  shape={spec['shape']:<15}  dtype={spec['dtype']}")

    print()
    env.close()


if __name__ == "__main__":
    main()
