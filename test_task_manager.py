from task_manager import add_task


def test_add_task():
    tasks = []
    add_task(tasks, "Study DevOps")

    assert len(tasks) == 1
    assert tasks[0]["description"] == "Study DevOps"


def test_new_task_not_completed():
    tasks = []
    add_task(tasks, "Study DevOps")

    assert tasks[0]["completed"] is False


def test_add_multiple_tasks():
    tasks = []
    add_task(tasks, "Study DevOps")
    add_task(tasks, "Write report")

    assert len(tasks) == 2