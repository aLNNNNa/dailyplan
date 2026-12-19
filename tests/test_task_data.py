import json
import tempfile
import unittest
from datetime import date
from unittest.mock import patch

from utils.task_data import (
    complete_task,
    create_task,
    get_overdue_status,
    get_task_status,
    load_tasks,
    save_tasks,
)


class TaskDataTests(unittest.TestCase):
    def setUp(self):
        self.tasks = {}

    def test_create_daily_task(self):
        new_task = {
            "name": "喝水",
            "cycle": "daily",
            "target": 1,
            "reminder": "09:00",
            "deadline": "22:00",
        }

        self.assertTrue(create_task(self.tasks, new_task))
        task = self.tasks["task1"]
        self.assertEqual(task["unit"], "次")
        self.assertEqual(task["start_date"], str(date.today()))
        self.assertEqual(task["completion_history"], [])

    def test_duplicate_task_is_rejected(self):
        first = {
            "name": "阅读",
            "cycle": "daily",
            "target": 1,
            "reminder": "09:00",
            "deadline": "22:00",
        }
        second = dict(first)

        self.assertTrue(create_task(self.tasks, first))
        self.assertFalse(create_task(self.tasks, second))

    def test_duplicate_completion_is_rejected(self):
        task = {
            "name": "运动",
            "cycle": "daily",
            "target": 1,
            "reminder": "09:00",
            "deadline": "23:00",
            "unit": "次",
            "create_date": str(date.today()),
            "start_date": str(date.today()),
            "end_date": str(date.today()),
            "completion_history": [],
            "overdue_history": [],
            "overdue_completion_history": [],
        }
        self.tasks["task1"] = task

        self.assertTrue(complete_task(self.tasks, "task1"))
        self.assertFalse(complete_task(self.tasks, "task1"))

    @patch("utils.task_data.get_input", return_value=None)
    def test_cancelled_overdue_reason_is_not_saved(self, _mock_input):
        task = {
            "name": "逾期任务",
            "cycle": "daily",
            "target": 1,
            "start_date": "2020-01-01",
            "end_date": "2020-01-01",
            "completion_history": [],
            "overdue_history": [],
            "overdue_completion_history": [],
        }

        self.assertEqual(get_task_status(task), "overdue")
        self.assertFalse(get_overdue_status(task))
        self.assertEqual(task["overdue_history"], [])

    def test_load_recovers_from_invalid_json(self):
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as file:
            file.write("{bad json")
            path = file.name

        self.assertEqual(load_tasks(path), {})
        with open(path, "r", encoding="utf-8") as file:
            self.assertEqual(json.load(file), {})

    def test_save_and_load_preserve_chinese(self):
        with tempfile.NamedTemporaryFile(delete=False) as file:
            path = file.name

        self.assertTrue(save_tasks({"task1": {"name": "阅读"}}, path))
        self.assertEqual(load_tasks(path)["task1"]["name"], "阅读")


if __name__ == "__main__":
    unittest.main()
