from task_manager import add_task, delete_task, complete_task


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

def test_delete_task():
    tasks = []
    add_task(tasks, "Study DevOps")
    deleted_task = delete_task(tasks, 0)
    assert deleted_task["description"] == "Study DevOps"
    assert len(tasks) == 0


def test_delete_invalid_index():
    tasks = []
    add_task(tasks, "Study DevOps")
    assert delete_task(tasks, 5) is None
    assert len(tasks) == 1


def test_delete_from_empty_list():
    tasks = []
    assert delete_task(tasks, 0) is None

def test_complete_task():
    tasks = []
    add_task(tasks, "Study DevOps")
    complete_task(tasks, 0)
    assert tasks[0]["completed"] is True


def test_complete_invalid_index():
    tasks = []
    add_task(tasks, "Study DevOps")
    assert complete_task(tasks, 5) is None
    assert tasks[0]["completed"] is False


def test_complete_empty_list():
    tasks = []
    assert complete_task(tasks, 0) is None

def test_add_empty_task():
    tasks = []
    assert add_task(tasks, "") is None
    assert len(tasks) == 0


def test_add_whitespace_task():
    tasks = []
    assert add_task(tasks, "   ") is None
    assert len(tasks) == 0


def test_strip_task_description():
    tasks = []
    add_task(tasks, "  Study DevOps  ")
    assert tasks[0]["description"] == "Study DevOps"