class TodoList:

    def __init__(self):
        self.tasks = []
    
    def add_task(self, name):
        if not name.strip():
            raise ValueError("Название задачи не может быть пустым")
        self.tasks.append(name)
