
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

tasks = []


def add_task(title, description, due_date, task_list=None):
    if task_list is None:
        task_list = tasks

    task = {
        "title": validate_task_title(title),
        "description": validate_task_description(description),
        "due_date": validate_due_date(due_date),
        "completed": False,
    }

    task_list.append(task)
    print("Task added successfully!")
    return task


def mark_task_as_complete(index, task_list=None):
    if task_list is None:
        task_list = tasks

    if isinstance(index, bool) or not isinstance(index, int):
        raise IndexError("Invalid task number.")
    if index < 0 or index >= len(task_list):
        raise IndexError("Invalid task number.")

    task_list[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(task_list=None):
    if task_list is None:
        task_list = tasks

    pending = [
        (i, task) for i, task in enumerate(task_list) if not task["completed"]
    ]

    if len(pending) == 0:
        print("No pending tasks.")
        return []

    for i, task in pending:
        print(
            f"{i + 1}. {task['title']} - {task['description']} "
            f"(Due: {task['due_date']})"
        )
    return pending


def calculate_progress(task_list=None):
    if task_list is None:
        task_list = tasks

    if len(task_list) == 0:
        return 0.0

    completed = len([task for task in task_list if task["completed"]])
    return (completed / len(task_list)) * 100