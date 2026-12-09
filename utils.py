def count_tasks(tasks):
    return len(tasks)

def clear_tasks(tasks):
    tasks.clear()

def search_tasks(tasks, query):
    return [task for task in tasks if query.lower() in task.lower()]
