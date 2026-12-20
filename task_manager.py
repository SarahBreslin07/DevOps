"""Functions for managing tasks in the To-Do List application."""

def add_task(tasks, description):
    """Add a new task to the task list."""
    task = {
        "description": description,
        "completed": False
    }

    tasks.append(task)
    return task

def delete_task(tasks, index):
    """Remove a task from the task list."""
    if 0 <= index < len(tasks):
        return tasks.pop(index)
    return None