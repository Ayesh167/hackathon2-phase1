"""
Comprehensive test to verify the fix for the todo application.
This test replicates the scenario described in the original issue.
"""
from src.tasks import add_task, delete_task, find_task_by_id, tasks

def test_original_issue():
    print("Testing the original issue scenario...")
    
    # Clear existing tasks for clean test
    global tasks
    tasks.clear()
    
    # Add 3 tasks to replicate the original issue scenario
    task1 = add_task("Task 1", "Description for task 1")
    print(f"Added task 1 with ID: {task1.id}")
    
    task2 = add_task("Task 2", "Description for task 2")
    print(f"Added task 2 with ID: {task2.id}")
    
    task3 = add_task("Task 3", "Description for task 3")
    print(f"Added task 3 with ID: {task3.id}")
    
    print(f"Current tasks: {[(t.id, t.title) for t in tasks]}")
    
    # Try to delete the first task (ID 1) - this was failing in the original issue
    print(f"\nAttempting to delete task with ID 1 (as in the original issue)")
    deleted = delete_task(1)
    if deleted:
        print(f"Successfully deleted task with ID 1")
    else:
        print(f"Failed to delete task with ID 1")
    
    print(f"Tasks after deletion: {[(t.id, t.title) for t in tasks]}")
    
    # Try to find the deleted task
    found_task = find_task_by_id(1)
    if found_task:
        print(f"ERROR: Found task with ID 1 that should have been deleted")
        return False
    else:
        print(f"SUCCESS: Task with ID 1 properly deleted")
    
    # Verify other tasks still exist
    found_task2 = find_task_by_id(2)
    if found_task2:
        print(f"SUCCESS: Task with ID 2 still exists")
    else:
        print(f"ERROR: Task with ID 2 not found when it should exist")
        return False
    
    found_task3 = find_task_by_id(3)
    if found_task3:
        print(f"SUCCESS: Task with ID 3 still exists")
    else:
        print(f"ERROR: Task with ID 3 not found when it should exist")
        return False
    
    # Add another task to make sure ID generation still works
    task4 = add_task("Task 4", "Description for task 4")
    print(f"Added task 4 with ID: {task4.id}")
    
    if task4.id == 4:
        print(f"SUCCESS: New task got correct ID (4)")
    else:
        print(f"ERROR: New task got wrong ID: {task4.id}, expected 4")
        return False
    
    print(f"Final tasks: {[(t.id, t.title) for t in tasks]}")
    
    print("\nAll tests passed! The original issue has been fixed.")
    return True

if __name__ == "__main__":
    test_original_issue()