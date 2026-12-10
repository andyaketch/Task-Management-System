from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be text.")
    title = title.strip()
    if len(title) == 0:
        raise ValueError("Task title cannot be empty.")
    return title


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Task description must be text.")
    description = description.strip()
    if len(description) == 0:
        raise ValueError("Task description cannot be empty.")
    return description


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date must be text in YYYY-MM-DD format.")
    due_date = due_date.strip()
    if len(due_date) == 0:
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date. Use YYYY-MM-DD format.")
    return due_date