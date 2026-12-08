import tempfile
import unittest
from pathlib import Path

from src.task_tracker import add_task, complete_task, format_tasks, load_tasks


class TaskTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.task_file = Path(self.temp_dir.name) / "tasks.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_task_assigns_id_and_saves_title(self):
        task = add_task("Learn Git", self.task_file)
        self.assertEqual(task["id"], 1)
        self.assertEqual(load_tasks(self.task_file)[0]["title"], "Learn Git")

    def test_complete_task_updates_status(self):
        add_task("Create a branch", self.task_file)
        self.assertTrue(complete_task(1, self.task_file))
        self.assertTrue(load_tasks(self.task_file)[0]["completed"])

    def test_complete_unknown_task_returns_false(self):
        self.assertFalse(complete_task(99, self.task_file))

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            add_task("   ", self.task_file)

    def test_format_empty_list(self):
        self.assertIn("No tasks", format_tasks([]))


if __name__ == "__main__":
    unittest.main()
