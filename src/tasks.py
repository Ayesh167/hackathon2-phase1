"""
Module for task data model and operations.
"""
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Task:
    """
    Represents a todo task with id, title, description, and completion status.
    """
    id: int
    title: str
    description: str
    completed: bool = False


# In-memory storage for tasks
tasks: List[Task] = []
_next_id: int = 1


def get_next_id() -> int:
    """
    Get the next available ID for a new task.
    """
    global _next_id
    return _next_id


def increment_next_id() -> None:
    """
    Increment the next ID counter.
    """
    global _next_id
    _next_id += 1


def add_task(title: str, description: str = "") -> Task:
    """
    Add a new task with the given title and optional description.

    Args:
        title: The task title (required)
        description: The task description (optional)

    Returns:
        The newly created Task object
    """
    from utils import generate_id

    task_id = generate_id()
    new_task = Task(
        id=task_id,
        title=title,
        description=description,
        completed=False
    )
    tasks.append(new_task)
    return new_task


def get_all_tasks() -> List[Task]:
    """
    Get all tasks.

    Returns:
        A list of all Task objects
    """
    return tasks


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
    """
    Update a task's details by ID.

    Args:
        task_id: The ID of the task to update
        title: The new title (optional)
        description: The new description (optional)

    Returns:
        The updated Task object, or None if task not found
    """
    task = find_task_by_id(task_id)
    if task:
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task
    return None


def delete_task(task_id: int) -> bool:
    """
    Delete a task by ID.

    Args:
        task_id: The ID of the task to delete

    Returns:
        True if the task was deleted, False if not found
    """
    global tasks
    initial_length = len(tasks)
    tasks = [task for task in tasks if task.id != task_id]
    return len(tasks) != initial_length


def mark_task_complete(task_id: int, completed: bool = True) -> Optional[Task]:
    """
    Mark a task as complete or incomplete.

    Args:
        task_id: The ID of the task to update
        completed: Whether the task is completed (default True)

    Returns:
        The updated Task object, or None if task not found
    """
    task = find_task_by_id(task_id)
    if task:
        task.completed = completed
        return task
    return None


def find_task_by_id(task_id: int) -> Optional[Task]:
    """
    Find a task by its ID.

    Args:
        task_id: The ID to search for

    Returns:
        The Task object if found, None otherwise
    """
    for task in tasks:
        if task.id == task_id:
            return task
    return None