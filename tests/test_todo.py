import unittest
from tdd.todo import TodoList


class TestTodoList(unittest.TestCase):

    # Проверка создания пустого списка задач
    def test_empty_list(self):
        todo = TodoList()
        self.assertEqual(todo.tasks, [])

        # Проверка добавления задачи
    def test_add_task(self):
        todo = TodoList()
        todo.add_task("Изучить TDD")
        self.assertEqual(todo.tasks, ["Изучить TDD"])

        # Проверка добавления нескольких задач
    def test_add_multiple_tasks(self):
        todo = TodoList()
        todo.add_tasks(["Изучить Python", "Настроить CI"])
        self.assertEqual(
            todo.tasks,
            ["Изучить Python", "Настроить CI"]
        )

if __name__ == "__main__":
    unittest.main()
