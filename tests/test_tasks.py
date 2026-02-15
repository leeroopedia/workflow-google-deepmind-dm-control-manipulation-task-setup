"""Tests for task discovery and loading."""

import unittest

from src.tasks.registry import list_all_tasks, list_tags, list_tasks_by_tag


class TestTaskRegistry(unittest.TestCase):
    """Tests for the manipulation task registry."""

    def test_list_all_tasks_returns_nonempty(self):
        tasks = list_all_tasks()
        self.assertGreater(len(tasks), 0)

    def test_list_all_tasks_is_sorted(self):
        tasks = list_all_tasks()
        self.assertEqual(tasks, sorted(tasks))

    def test_list_tags_returns_known_tags(self):
        tags = list_tags()
        self.assertIn("features", tags)
        self.assertIn("vision", tags)

    def test_list_tasks_by_tag_features(self):
        tasks = list_tasks_by_tag("features")
        self.assertGreater(len(tasks), 0)
        for name in tasks:
            self.assertIn("features", name)

    def test_list_tasks_by_tag_invalid(self):
        with self.assertRaises(ValueError):
            list_tasks_by_tag("nonexistent_tag")

    def test_reach_tasks_present(self):
        tasks = list_all_tasks()
        self.assertIn("reach_site_features", tasks)

    def test_lift_tasks_present(self):
        tasks = list_all_tasks()
        self.assertIn("lift_brick_features", tasks)


if __name__ == "__main__":
    unittest.main()
