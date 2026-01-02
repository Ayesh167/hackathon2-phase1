"""
Unit tests for the task functionality.
"""
import unittest
import sys
import os

# Add the src directory to the Python path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tasks import Task, add_task, get_all_tasks, update_task, delete_task, mark_task_complete
from utils import generate_id


class TestTaskOperations(unittest.TestCase):
    """Test cases for task operations."""

    def setUp(self):
        """Reset the tasks list before each test."""
        import tasks
        tasks.tasks = []
        tasks._next_id = 1  # Reset ID counter

    def test_add_task(self):
        """Test adding a new task."""
        task = add_task("Test Task", "Test Description")

        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.completed, False)
        self.assertEqual(len(get_all_tasks()), 1)

    def test_add_task_without_description(self):
        """Test adding a task without a description."""
        task = add_task("Test Task")

        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertEqual(task.completed, False)

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        add_task("Task 1", "Description 1")
        add_task("Task 2", "Description 2")

        all_tasks = get_all_tasks()

        self.assertEqual(len(all_tasks), 2)
        self.assertEqual(all_tasks[0].title, "Task 1")
        self.assertEqual(all_tasks[1].title, "Task 2")

    def test_update_task_title(self):
        """Test updating a task's title."""
        task = add_task("Original Title", "Original Description")
        updated_task = update_task(task.id, title="Updated Title")

        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Original Description")

    def test_update_task_description(self):
        """Test updating a task's description."""
        task = add_task("Original Title", "Original Description")
        updated_task = update_task(task.id, description="Updated Description")

        self.assertEqual(updated_task.title, "Original Title")
        self.assertEqual(updated_task.description, "Updated Description")

    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        task = add_task("Original Title", "Original Description")
        updated_task = update_task(task.id, title="Updated Title", description="Updated Description")

        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Updated Description")

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist."""
        result = update_task(999, title="Updated Title")

        self.assertIsNone(result)

    def test_delete_task(self):
        """Test deleting a task."""
        task = add_task("Test Task", "Test Description")
        initial_count = len(get_all_tasks())

        deleted = delete_task(task.id)

        self.assertTrue(deleted)
        self.assertEqual(len(get_all_tasks()), initial_count - 1)

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        initial_count = len(get_all_tasks())

        deleted = delete_task(999)

        self.assertFalse(deleted)
        self.assertEqual(len(get_all_tasks()), initial_count)

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = add_task("Test Task", "Test Description")

        updated_task = mark_task_complete(task.id, True)

        self.assertTrue(updated_task.completed)

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = add_task("Test Task", "Test Description")
        # First mark as complete
        mark_task_complete(task.id, True)

        # Then mark as incomplete
        updated_task = mark_task_complete(task.id, False)

        self.assertFalse(updated_task.completed)

    def test_mark_nonexistent_task(self):
        """Test marking a task that doesn't exist."""
        result = mark_task_complete(999, True)

        self.assertIsNone(result)


if __name__ == '__main__':
    unittest.main()