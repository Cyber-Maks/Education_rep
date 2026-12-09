import unittest
from utils import search_tasks


class TestSearchTasks(unittest.TestCase):

    def test_search(self):
        self.assertEqual(
            search_tasks(["Python", "Docker"], "python"),
            ["Python"]
        )

    def test_no_results(self):
        self.assertEqual(search_tasks(["Docker"], "Git"), [])
