#!/usr/bin/env python3
"""List all available dm_control manipulation tasks and their tags.

Usage:
    python scripts/list_tasks.py
    python scripts/list_tasks.py --tag features
    python scripts/list_tasks.py --tag easy
    python scripts/list_tasks.py --help
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.tasks import list_all_tasks, list_tags, list_tasks_by_tag


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--tag", type=str, default=None,
        help="Filter tasks by tag (e.g. 'features', 'vision', 'easy').",
    )
    args = parser.parse_args()

    if args.tag:
        tasks = list_tasks_by_tag(args.tag)
        print(f"\nTasks with tag '{args.tag}' ({len(tasks)}):\n")
    else:
        tasks = list_all_tasks()
        tags = sorted(list_tags())
        print(f"\nAll registered manipulation tasks ({len(tasks)}):")
        print(f"Available tags: {tags}\n")

    for name in tasks:
        print(f"  {name}")
    print()


if __name__ == "__main__":
    main()
