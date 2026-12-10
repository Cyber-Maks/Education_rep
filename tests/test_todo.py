import unittest
from tdd.todo import TodoList


class TestTodoList(unittest.TestCase):

    # Проверка поиска задачи по названию
    def test_search_tasks(self):
        todo = TodoList()
        todo.add_tasks(["Изучить Python", "Docker", "Git"])
        self.assertEqual(
            todo.search_tasks("python"),
            ["Изучить Python"]
        )

    # Проверка создания пустого списка задач
    def test_empty_list(self):
        todo = TodoList()
        self.assertEqual(todo.tasks, [])

    # Проверка очистки списка задач
    def test_clear_tasks(self):
        todo = TodoList()
        todo.add_tasks(["Python", "Docker"])
        todo.complete_task("Python")
        todo.clear_tasks()
        self.assertEqual(todo.tasks, [])
        self.assertEqual(todo.completed_tasks, set())

    # Проверка редактирования названия задачи
    def test_edit_task(self):
        todo = TodoList()
        todo.add_task("Python")
        todo.edit_task("Python", "Изучить Python")
        self.assertEqual(todo.tasks, ["Изучить Python"])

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

        # Проверка запрета пустого названия
    def test_empty_task_name(self):
        todo = TodoList()
        with self.assertRaises(ValueError):
            todo.add_task("")

        # Проверка количества задач
    def test_count_tasks(self):
        todo = TodoList()
        todo.add_tasks(["Python", "Docker"])
        self.assertEqual(todo.count_tasks(), 2)

        # Проверка удаления задачи
    def test_remove_task(self):
        todo = TodoList()
        todo.add_tasks(["Python", "Docker"])
        todo.remove_task("Python")
        self.assertEqual(todo.tasks, ["Docker"])

        # Проверка удаления несуществующей задачи
    def test_remove_missing_task(self):
        todo = TodoList()
        todo.add_task("Python")
        todo.remove_task("Docker")
        self.assertEqual(todo.tasks, ["Python"])


        # Проверка выполнения задачи
    def test_complete_task(self):
        todo = TodoList()
        todo.add_task("Python")
        todo.complete_task("Python")
        self.assertIn("Python", todo.completed_tasks)

        # Проверка начального статуса задачи
    def test_initial_task_status(self):
        todo = TodoList()
        todo.add_task("Python")
        self.assertFalse(todo.is_completed("Python"))

        # Проверка повторного открытия задачи
    def test_reopen_task(self):
        todo = TodoList()
        todo.add_task("Python")
        todo.complete_task("Python")
        todo.reopen_task("Python")
        self.assertFalse(todo.is_completed("Python"))

        # Проверка получения выполненных задач
    def test_get_completed_tasks(self):
        todo = TodoList()
        todo.add_tasks(["Python", "Docker", "Git"])
        todo.complete_task("Python")
        todo.complete_task("Git")
        self.assertEqual(
            todo.get_completed_tasks(),
            ["Python", "Git"]
        )

        # Проверка получения невыполненных задач
    def test_get_pending_tasks(self):
        todo = TodoList()
        todo.add_tasks(["Python", "Docker", "Git"])
        todo.complete_task("Python")
        self.assertEqual(
            todo.get_pending_tasks(),
            ["Docker", "Git"]
        )


if __name__ == "__main__":
    unittest.main()
