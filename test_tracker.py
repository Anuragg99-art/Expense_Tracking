"""Small automated tests for the Student Task Tracker."""
import unittest
import tempfile
from pathlib import Path
from database import create_table, add_task, get_tasks, mark_task_complete, delete_task, get_summary

class TaskTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db = str(Path(self.temp_dir.name) / "test_tasks.db")
        create_table(self.db)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_view_task(self):
        add_task("Finish Python assignment", "Programming", "2026-12-20", "High", self.db)
        tasks = get_tasks(self.db)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["priority"], "High")

    def test_mark_task_complete(self):
        task_id = add_task("Revise SQL", "DBMS", "2026-12-21", "Medium", self.db)
        self.assertTrue(mark_task_complete(task_id, self.db))
        self.assertEqual(get_tasks(self.db)[0]["status"], "Completed")

    def test_delete_task(self):
        task_id = add_task("Read chapter", "Maths", "2026-12-22", "Low", self.db)
        self.assertTrue(delete_task(task_id, self.db))
        self.assertEqual(get_tasks(self.db), [])

    def test_invalid_priority_is_rejected(self):
        with self.assertRaises(ValueError):
            add_task("Do lab", "Electronics", "2026-12-22", "Urgent", self.db)

if __name__ == "__main__":
    unittest.main()
