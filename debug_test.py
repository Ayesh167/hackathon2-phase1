"""
Debug script to understand the delete_task behavior.
"""
from src.tasks import add_task, delete_task, find_task_by_id, tasks

def debug_delete():
    print("Debugging delete_task function...")
    
    # Clear existing tasks for clean test
    global tasks
    tasks.clear()
    
    # Add a few tasks
    task1 = add_task("First task", "Description for first task")
    print(f"Added task 1 with ID: {task1.id}")
    
    task2 = add_task("Second task", "Description for second task")
    print(f"Added task 2 with ID: {task2.id}")
    
    print(f"Before deletion - tasks: {[(t.id, t.title) for t in tasks]}")
    print(f"Before deletion - task list id: {id(tasks)}")
    
    # Try to delete the first task
    print(f"\nAttempting to delete task with ID {task1.id}")
    initial_length = len(tasks)
    print(f"Initial length: {initial_length}")
    
    # Debug the list comprehension
    filtered_tasks = [task for task in tasks if task.id != task1.id]
    print(f"After list comprehension - filtered tasks: {[(t.id, t.title) for t in filtered_tasks]}")
    print(f"After list comprehension - original tasks: {[(t.id, t.title) for t in tasks]}")
    
    # Now apply the actual deletion
    deleted = delete_task(task1.id)
    print(f"Delete function returned: {deleted}")
    print(f"After delete_task call - tasks: {[(t.id, t.title) for t in tasks]}")
    
    # Check if the task still exists
    found_task = find_task_by_id(task1.id)
    print(f"find_task_by_id({task1.id}) returned: {found_task}")

if __name__ == "__main__":
    debug_delete()