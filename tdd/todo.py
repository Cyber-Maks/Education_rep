class TodoList:

    def __init__(self):
        self.tasks = []
        self.completed_tasks = set()
    
    def add_task(self, name):
        if not name.strip():
            raise ValueError("Название задачи не может быть пустым")
        self.tasks.append(name)

    def add_tasks(self, names):
        for name in names:
            self.add_task(name)

    def edit_task(self, old_name, new_name):
        if old_name in self.tasks:
            index = self.tasks.index(old_name)
            self.tasks[index] = new_name

    def clear_tasks(self):
        self.tasks.clear()
        self.completed_tasks.clear()

    def search_tasks(self, query):
        return [
            task for task in self.tasks
            if query.lower() in task.lower()
        ]

    def count_tasks(self):
        return len(self.tasks)

    def remove_task(self, name):
        if name in self.tasks:
            self.tasks.remove(name)

    def complete_task(self, name):
        if name in self.tasks:
            self.completed_tasks.add(name)

    def is_completed(self, name):
        return name in self.completed_tasks

    def reopen_task(self, name):
        self.completed_tasks.discard(name)


    def get_completed_tasks(self):
        return [
            task for task in self.tasks
            if self.is_completed(task)
        ]

    def get_pending_tasks(self):
        return [
            task for task in self.tasks
            if not self.is_completed(task)
        ]
