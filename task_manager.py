"""Functions for managing tasks in the To-Do List application."""

def add_task(tasks, description):
    """Add a new task after validating its description."""
    description = description.strip()

    if not description:
        return None
    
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

def complete_task(tasks, index):
    """Mark the selected task as completed."""
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        return tasks[index]
    return None