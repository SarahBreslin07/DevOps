def add_task(tasks, description):
    """Add a new task to the task list."""
    task = {
        "description": description,
        "completed": False
    }

    tasks.append(task)
    return task