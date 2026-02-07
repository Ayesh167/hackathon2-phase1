"""
Test script to specifically check edge cases in the task management system.
"""
from src.tasks import add_task, delete_task, find_task_by_id, tasks, get_all_tasks, _next_id

def test_edge_cases():
    print("Testing edge cases in task management...")
    
    # Clear existing tasks for clean test
    global tasks
    tasks.clear()
    
    print(f"Initial _next_id: {src.tasks._next_id}")
    
    print("\n=== Test 1: Adding and deleting tasks repeatedly ===")
    
    # Add 3 tasks
    t1 = add_task("Task 1", "Desc 1")
    t2 = add_task("Task 2", "Desc 2") 
    t3 = add_task("Task 3", "Desc 3")
    print(f"Added tasks: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    # Delete middle task
    delete_task(2)
    print(f"After deleting ID 2: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    # Add new task
    t4 = add_task("Task 4", "Desc 4")
    print(f"After adding new task: {[(t.id, t.title) for t in get_all_tasks()]}")
    print(f"New task ID: {t4.id}")
    
    print("\n=== Test 2: Deleting all tasks and adding new ones ===")
    
    # Delete all remaining tasks
    delete_task(1)
    delete_task(3)
    delete_task(4)
    print(f"After deleting all tasks: {[(t.id, t.title) for t in get_all_tasks()]}")
    print(f"Number of tasks: {len(get_all_tasks())}")
    
    # Add new tasks
    t5 = add_task("Task 5", "Desc 5")
    t6 = add_task("Task 6", "Desc 6")
    print(f"After adding new tasks: {[(t.id, t.title) for t in get_all_tasks()]}")
    print(f"New task IDs: {t5.id}, {t6.id}")
    
    print("\n=== Test 3: Large number of tasks ===")
    
    # Add many tasks to make sure we can handle more than 4
    for i in range(7, 12):  # Add 5 more tasks (IDs 7-11)
        t = add_task(f"Task {i}", f"Desc {i}")
        print(f"Added task with ID: {t.id}")
    
    print(f"Total tasks now: {len(get_all_tasks())}")
    print(f"All task IDs: {[t.id for t in get_all_tasks()]}")
    
    print("\n=== Test 4: Delete multiple tasks in sequence ===")
    
    # Delete several tasks in sequence
    delete_task(6)
    delete_task(8)
    delete_task(10)
    print(f"After deleting some tasks: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    # Add more tasks
    t12 = add_task("Task 12", "Desc 12")
    t13 = add_task("Task 13", "Desc 13")
    print(f"After adding more tasks: {[(t.id, t.title) for t in get_all_tasks()]}")
    
    print("\nEdge case testing completed successfully!")

if __name__ == "__main__":
    # Import here to avoid circular import issues
    import src.tasks
    test_edge_cases()