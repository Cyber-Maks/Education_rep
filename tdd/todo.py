class TodoList:

    def __init__(self):
        self.tasks = []
    
    def add_task(self, name):
        self.tasks.append(name)


    def add_tasks(self, names):
        self.tasks.extend(names)
