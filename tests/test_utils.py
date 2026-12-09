import unittest
from utils import count_tasks, clear_tasks


class TestTaskUtils(unittest.TestCase):

    def test_count_empty(self):
        self.assertEqual(count_tasks([]), 0)

    def test_count_tasks(self):
        self.assertEqual(count_tasks(["first", "second"]), 2)

    def test_clear_tasks(self):
        tasks = ["first", "second"]
        clear_tasks(tasks)
        self.assertEqual(tasks, [])


if __name__ == "__main__":
    unittest.main()
