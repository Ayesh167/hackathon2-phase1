"""
Test script to verify the fix for the todo application ID generation issue.
"""
from src.tasks import add_task, delete_task, find_task_by_id, tasks

def test_id_generation():
    print("Testing ID generation and deletion...")
    
    # Clear existing tasks for clean test
    global tasks
    tasks.clear()
    
    # Add a few tasks
    task1 = add_task("First task", "Description for first task")
    print(f"Added task 1 with ID: {task1.id}")
    
    task2 = add_task("Second task", "Description for second task")
    print(f"Added task 2 with ID: {task2.id}")
    
    task3 = add_task("Third task", "Description for third task")
    print(f"Added task 3 with ID: {task3.id}")
    
    print(f"Current tasks: {[(t.id, t.title) for t in tasks]}")
    
    # Try to delete the first task
    print(f"\nAttempting to delete task with ID {task1.id}")
    deleted = delete_task(task1.id)
    if deleted:
        print(f"Successfully deleted task with ID {task1.id}")
    else:
        print(f"Failed to delete task with ID {task1.id}")
    
    print(f"Tasks after deletion: {[(t.id, t.title) for t in tasks]}")
    
    # Try to find the deleted task
    found_task = find_task_by_id(task1.id)
    if found_task:
        print(f"ERROR: Found task with ID {task1.id} that should have been deleted")
    else:
        print(f"SUCCESS: Task with ID {task1.id} properly deleted")
    
    # Try to find existing tasks
    found_task2 = find_task_by_id(task2.id)
    if found_task2:
        print(f"SUCCESS: Task with ID {task2.id} still exists")
    else:
        print(f"ERROR: Task with ID {task2.id} not found when it should exist")
    
    found_task3 = find_task_by_id(task3.id)
    if found_task3:
        print(f"SUCCESS: Task with ID {task3.id} still exists")
    else:
        print(f"ERROR: Task with ID {task3.id} not found when it should exist")
    
    print("\nTest completed!")

if __name__ == "__main__":
    test_id_generation()