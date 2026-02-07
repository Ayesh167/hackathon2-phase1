"""
Command-line interface for the todo application.
"""
from typing import Optional
from tasks import tasks, add_task, update_task, delete_task, mark_task_complete, find_task_by_id
from utils import validate_input, validate_task_id


def display_menu() -> None:
    """
    Display the main menu options to the user.
    """
    print("\n--- Todo Application Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("---------------------------")


def get_user_input() -> str:
    """
    Get user input from the command line.
    """
    return input("Enter your choice (1-6): ").strip()


def handle_add_task() -> None:
    """
    Handle the add task functionality.
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    if not validate_input(title):
        print("Error: Task title cannot be empty.")
        return

    description = input("Enter task description (optional): ").strip()

    try:
        new_task = add_task(title, description)
        print(f"Task added successfully with ID: {new_task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def display_tasks() -> None:
    """
    Display all tasks with their status indicators.
    """
    if not tasks:
        print("\nNo tasks to display.")
        return

    print("\n--- All Tasks ---")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{status} ID: {task.id} | Title: {task.title} | Description: {task.description}")


def handle_update_task() -> None:
    """
    Handle the update task functionality.
    """
    print("\n--- Update Task ---")
    task_id_input = input("Enter task ID to update: ").strip()

    if not validate_task_id(task_id_input):
        print("Error: Invalid task ID. Please enter a positive integer.")
        return

    task_id = int(task_id_input)
    task = find_task_by_id(task_id)

    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current task: ID {task.id} | Title: {task.title} | Description: {task.description}")

    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
    new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

    # If user pressed Enter without typing anything, keep the current value
    if new_title == "":
        new_title = None
    elif not validate_input(new_title):
        print("Error: Task title cannot be empty.")
        return
    else:
        new_title = new_title

    if new_description == "":
        new_description = None
    else:
        new_description = new_description

    updated_task = update_task(task_id, new_title, new_description)
    if updated_task:
        print(f"Task {task_id} updated successfully.")
    else:
        print(f"Error: Failed to update task {task_id}.")


def handle_delete_task() -> None:
    """
    Handle the delete task functionality.
    """
    print("\n--- Delete Task ---")
    task_id_input = input("Enter task ID to delete: ").strip()

    if not validate_task_id(task_id_input):
        print("Error: Invalid task ID. Please enter a positive integer.")
        return

    task_id = int(task_id_input)
    task = find_task_by_id(task_id)

    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"About to delete: ID {task.id} | Title: {task.title} | Description: {task.description}")
    confirm = input("Are you sure you want to delete this task? (y/N): ").strip().lower()

    if confirm in ['y', 'yes']:
        deleted = delete_task(task_id)
        if deleted:
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Error: Failed to delete task {task_id}.")
    else:
        print("Task deletion cancelled.")


def handle_mark_task() -> None:
    """
    Handle the mark task complete/incomplete functionality.
    """
    print("\n--- Mark Task Complete/Incomplete ---")
    task_id_input = input("Enter task ID to update status: ").strip()

    if not validate_task_id(task_id_input):
        print("Error: Invalid task ID. Please enter a positive integer.")
        return

    task_id = int(task_id_input)
    task = find_task_by_id(task_id)

    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current task: ID {task.id} | Title: {task.title} | Status: {'[x] Complete' if task.completed else '[ ] Incomplete'}")

    status_input = input("Mark as (C)omplete or (I)ncomplete? (C/I): ").strip().lower()

    if status_input in ['c', 'complete']:
        completed = True
    elif status_input in ['i', 'incomplete']:
        completed = False
    else:
        print("Invalid input. Please enter 'C' for complete or 'I' for incomplete.")
        return

    updated_task = mark_task_complete(task_id, completed)
    if updated_task:
        status_text = "complete" if completed else "incomplete"
        print(f"Task {task_id} marked as {status_text} successfully.")
    else:
        print(f"Error: Failed to update task {task_id} status.")


def handle_choice(choice: str) -> bool:
    """
    Handle the user's menu choice.

    Args:
        choice: The user's menu choice

    Returns:
        True if the application should continue, False to exit
    """
    if choice == "1":
        handle_add_task()
    elif choice == "2":
        display_tasks()
    elif choice == "3":
        handle_update_task()
    elif choice == "4":
        handle_delete_task()
    elif choice == "5":
        handle_mark_task()
    elif choice == "6":
        print("Exiting the application. Goodbye!")
        return False
    else:
        print("Invalid choice. Please enter a number between 1-6.")

    return True


def run_cli() -> None:
    """
    Run the main CLI loop.
    """
    while True:
        display_menu()
        choice = get_user_input()

        if not handle_choice(choice):
            break