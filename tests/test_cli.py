"""
Integration tests for the CLI functionality.
"""
import unittest
import sys
import os
from unittest.mock import patch, MagicMock

# Add the src directory to the Python path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tasks import add_task, get_all_tasks
from cli import handle_add_task, display_tasks, handle_choice


class TestCLIIntegration(unittest.TestCase):
    """Integration tests for CLI functionality."""

    def setUp(self):
        """Reset the tasks list before each test."""
        import tasks
        tasks.tasks = []
        tasks._next_id = 1  # Reset ID counter

    @patch('builtins.input')
    @patch('builtins.print')
    def test_handle_add_task(self, mock_print, mock_input):
        """Test adding a task via CLI."""
        # Mock user input
        mock_input.side_effect = ["Test Title", "Test Description"]

        handle_add_task()

        # Check that the task was added
        all_tasks = get_all_tasks()
        self.assertEqual(len(all_tasks), 1)
        self.assertEqual(all_tasks[0].title, "Test Title")
        self.assertEqual(all_tasks[0].description, "Test Description")
        self.assertEqual(all_tasks[0].completed, False)

    @patch('builtins.input')
    @patch('builtins.print')
    def test_handle_add_task_without_description(self, mock_print, mock_input):
        """Test adding a task via CLI without description."""
        # Mock user input
        mock_input.side_effect = ["Test Title", ""]

        handle_add_task()

        # Check that the task was added
        all_tasks = get_all_tasks()
        self.assertEqual(len(all_tasks), 1)
        self.assertEqual(all_tasks[0].title, "Test Title")
        self.assertEqual(all_tasks[0].description, "")

    @patch('builtins.print')
    def test_display_tasks(self, mock_print):
        """Test displaying tasks via CLI."""
        # Add a test task
        add_task("Test Title", "Test Description")

        display_tasks()

        # Check that print was called with the task details
        mock_print.assert_called()

    def test_handle_choice_add_task(self):
        """Test handling choice '1' for adding a task."""
        with patch('cli.handle_add_task') as mock_handle_add:
            result = handle_choice("1")
            mock_handle_add.assert_called_once()
            self.assertTrue(result)

    def test_handle_choice_exit(self):
        """Test handling choice '6' for exiting."""
        result = handle_choice("6")
        self.assertFalse(result)

    def test_handle_choice_invalid(self):
        """Test handling invalid choice."""
        with patch('builtins.print') as mock_print:
            result = handle_choice("99")
            mock_print.assert_called_with("Invalid choice. Please enter a number between 1-6.")
            self.assertTrue(result)


if __name__ == '__main__':
    unittest.main()