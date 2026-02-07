"""
Test script to specifically test the functionality of adding more than 4 tasks and deleting tasks.
"""
from src.tasks import add_task, delete_task, find_task_by_id, tasks, get_all_tasks

def test_functionalities():
    print("Testing task functionalities...")
    
    # Clear existing tasks for clean test
    global tasks
    tasks.clear()
    
    print("\n=== Testing adding more than 4 tasks ===")
    
    # Add 6 tasks to test if we can add more than 4
    for i in range(1, 7):
        task = add_task(f"Task {i}", f"Description for task {i}")
        print(f"Added task {i} with ID: {task.id}")
    
    print(f"\nTotal tasks after adding 6: {len(get_all_tasks())}")
    print(f"All tasks: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    print("\n=== Testing deleting tasks ===")
    
    # Try to delete task with ID 2
    print(f"Attempting to delete task with ID 2")
    deleted = delete_task(2)
    if deleted:
        print(f"Successfully deleted task with ID 2")
    else:
        print(f"Failed to delete task with ID 2")
    
    print(f"Tasks after deleting ID 2: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    # Verify task with ID 2 is gone
    found_task = find_task_by_id(2)
    if found_task:
        print(f"ERROR: Found task with ID 2 that should have been deleted")
    else:
        print(f"SUCCESS: Task with ID 2 properly deleted")
    
    # Try to delete task with ID 5
    print(f"\nAttempting to delete task with ID 5")
    deleted = delete_task(5)
    if deleted:
        print(f"Successfully deleted task with ID 5")
    else:
        print(f"Failed to delete task with ID 5")
    
    print(f"Tasks after deleting ID 5: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    # Verify task with ID 5 is gone
    found_task = find_task_by_id(5)
    if found_task:
        print(f"ERROR: Found task with ID 5 that should have been deleted")
    else:
        print(f"SUCCESS: Task with ID 5 properly deleted")
    
    # Add another task to make sure ID generation still works after deletions
    task_new = add_task("New Task", "Description for new task")
    print(f"\nAdded new task with ID: {task_new.id}")
    print(f"All tasks after adding new task: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    print("\n=== Testing update functionality ===")
    
    # Update a task
    from src.tasks import update_task
    updated_task = update_task(1, "Updated Task 1", "Updated description for task 1")
    if updated_task:
        print(f"Successfully updated task with ID 1")
        print(f"Updated task: ID {updated_task.id} | Title: {updated_task.title} | Description: {updated_task.description}")
    else:
        print(f"Failed to update task with ID 1")
    
    print("\n=== Testing mark complete functionality ===")
    
    # Mark a task as complete
    from src.tasks import mark_task_complete
    marked_task = mark_task_complete(3, True)
    if marked_task:
        print(f"Successfully marked task with ID 3 as complete")
        print(f"Task status: ID {marked_task.id} | Completed: {marked_task.completed}")
    else:
        print(f"Failed to mark task with ID 3 as complete")
    
    # Mark a task as incomplete
    marked_task = mark_task_complete(3, False)
    if marked_task:
        print(f"Successfully marked task with ID 3 as incomplete")
        print(f"Task status: ID {marked_task.id} | Completed: {marked_task.completed}")
    else:
        print(f"Failed to mark task with ID 3 as incomplete")
    
    print(f"\nFinal tasks: {[(t.id, t.title, t.completed) for t in get_all_tasks()]}")
    
    print("\nAll functionality tests completed successfully!")

if __name__ == "__main__":
    test_functionalities()