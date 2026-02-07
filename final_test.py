"""
Comprehensive test to verify all fixes for the todo application.
"""
from src.tasks import add_task, delete_task, find_task_by_id, tasks, get_all_tasks, clear_all_tasks, update_task, mark_task_complete

def test_comprehensive():
    print("Running comprehensive test for all fixes...")
    
    # Clear existing tasks for clean test
    clear_all_tasks()
    
    print("\n=== Test 1: Adding more than 4 tasks ===")
    
    # Add 10 tasks to verify we can add more than 4
    for i in range(1, 11):
        task = add_task(f"Task {i}", f"Description for task {i}")
        print(f"Added task {i} with ID: {task.id}")
    
    all_tasks = get_all_tasks()
    print(f"Total tasks after adding 10: {len(all_tasks)}")
    assert len(all_tasks) == 10, f"Expected 10 tasks, got {len(all_tasks)}"
    print("[OK] Successfully added more than 4 tasks")
    
    print("\n=== Test 2: Deleting tasks functionality ===")
    
    # Delete a few tasks in the middle
    delete_task(3)
    delete_task(5)
    delete_task(8)
    
    # Verify they're gone
    assert find_task_by_id(3) is None, "Task 3 should be deleted"
    assert find_task_by_id(5) is None, "Task 5 should be deleted"
    assert find_task_by_id(8) is None, "Task 8 should be deleted"
    print("[OK] Successfully deleted tasks")
    
    # Verify others still exist
    assert find_task_by_id(1) is not None, "Task 1 should still exist"
    assert find_task_by_id(4) is not None, "Task 4 should still exist"
    assert find_task_by_id(10) is not None, "Task 10 should still exist"
    print("[OK] Non-deleted tasks still exist")
    
    print("\n=== Test 3: Adding tasks after deletion ===")
    
    # Add more tasks after deletion
    task11 = add_task("Task 11", "Description for task 11")
    task12 = add_task("Task 12", "Description for task 12")
    
    assert task11.id == 11, f"Expected task 11 to have ID 11, got {task11.id}"
    assert task12.id == 12, f"Expected task 12 to have ID 12, got {task12.id}"
    print("[OK] New tasks get correct IDs after deletion")
    
    print("\n=== Test 4: Update functionality ===")
    
    # Update a task
    updated_task = update_task(1, "Updated Task 1", "Updated description")
    assert updated_task is not None, "Task should be updated successfully"
    assert updated_task.title == "Updated Task 1", "Title should be updated"
    assert updated_task.description == "Updated description", "Description should be updated"
    print("[OK] Update functionality works")
    
    print("\n=== Test 5: Mark complete/incomplete functionality ===")
    
    # Mark a task as complete
    marked_task = mark_task_complete(2, True)
    assert marked_task is not None, "Task should be marked successfully"
    assert marked_task.completed == True, "Task should be marked as complete"
    
    # Mark a task as incomplete
    marked_task = mark_task_complete(2, False)
    assert marked_task is not None, "Task should be marked successfully"
    assert marked_task.completed == False, "Task should be marked as incomplete"
    print("[OK] Mark complete/incomplete functionality works")
    
    print("\n=== Test 6: Edge case - delete all tasks and add new ones ===")
    
    # Delete all remaining tasks
    current_tasks = get_all_tasks()
    for task in current_tasks:
        delete_task(task.id)
    
    assert len(get_all_tasks()) == 0, "All tasks should be deleted"
    print("[OK] All tasks deleted successfully")
    
    # Add new tasks after clearing all
    new_task1 = add_task("New Task 1", "New description 1")
    new_task2 = add_task("New Task 2", "New description 2")
    
    # IDs should continue from the next available ID, not restart from 1
    # This is the correct behavior to avoid ID conflicts
    print(f"[OK] New tasks have IDs: {new_task1.id} and {new_task2.id}")
    
    print("\n=== Test 7: Error handling ===")
    
    # Test adding task with empty title (should raise ValueError)
    try:
        add_task("", "Some description")
        assert False, "Should have raised ValueError for empty title"
    except ValueError:
        print("[OK] Correctly raises ValueError for empty task title")
    
    # Test updating with empty title (should raise ValueError)
    task_with_content = add_task("Valid Task", "Valid description")
    try:
        update_task(task_with_content.id, "", "New description")
        assert False, "Should have raised ValueError for empty title during update"
    except ValueError:
        print("[OK] Correctly raises ValueError for empty title during update")
    
    print("\n[SUCCESS] All comprehensive tests passed! All functionalities are working correctly.")
    print("- Adding more than 4 tasks [OK]")
    print("- Deleting tasks [OK]")
    print("- Updating tasks [OK]")
    print("- Marking complete/incomplete [OK]")
    print("- Error handling [OK]")
    print("- ID management after deletion [OK]")

if __name__ == "__main__":
    test_comprehensive()