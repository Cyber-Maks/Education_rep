import unittest
from tdd.todo import TodoList


class TestTodoList(unittest.TestCase):

    # Проверка создания пустого списка задач
    def test_empty_list(self):
        todo = TodoList()
        self.assertEqual(todo.tasks, [])


if __name__ == "__main__":
    unittest.main()
