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


def generate_id() -> int:
    """
    Generate a unique ID for a new task.
    """
    global _next_id
    new_id = _next_id
    _next_id += 1
    return new_id


def add_task(title: str, description: str = "") -> Task:
    """
    Add a new task with the given title and optional description.

    Args:
        title: The task title (required)
        description: The task description (optional)

    Returns:
        The newly created Task object
    """
    if not title.strip():
        raise ValueError("Task title cannot be empty or just whitespace")
        
    task_id = generate_id()
    new_task = Task(
        id=task_id,
        title=title.strip(),
        description=description.strip(),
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
    return tasks.copy()  # Return a copy to prevent external modification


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
            if title.strip():
                task.title = title.strip()
            else:
                raise ValueError("Task title cannot be empty or just whitespace")
        if description is not None:
            task.description = description.strip()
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
    # Filter out the task with the given ID and update the list in place
    tasks[:] = [task for task in tasks if task.id != task_id]
    # If the length changed, a task was removed
    task_was_deleted = len(tasks) != initial_length

    return task_was_deleted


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


def clear_all_tasks() -> None:
    """
    Clear all tasks from the list.
    """
    global tasks, _next_id
    tasks.clear()
    _next_id = 1  # Reset ID counter when clearing all tasks