"""
Utility functions for the todo application.
"""
from typing import List, Optional
from tasks import Task, tasks, get_next_id, increment_next_id


def generate_id() -> int:
    """
    Generate a unique ID for a new task.
    """
    # Find the next available ID
    current_id = get_next_id()
    while any(task.id == current_id for task in tasks):
        current_id = get_next_id()
        increment_next_id()

    increment_next_id()
    return current_id


def validate_input(text: str) -> bool:
    """
    Validate user input to ensure it's not empty or just whitespace.
    """
    return text.strip() != ""


def validate_task_id(task_id: str) -> bool:
    """
    Validate that the task ID is a positive integer.
    """
    try:
        id_num = int(task_id)
        return id_num > 0
    except ValueError:
        return False


def find_task_by_id(task_id: int) -> Optional[Task]:
    """
    Find a task by its ID.
    """
    for task in tasks:
        if task.id == task_id:
            return task
    return None