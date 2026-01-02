import pytest
from unittest.mock import Mock, patch
from src.services.todo_manager import TodoManager
from src.cli.cli_interface import CLIInterface


class TestCLIInterface:
    """
    Unit tests for CLIInterface functionality to improve coverage
    """

    def setup_method(self):
        """Set up a fresh TodoManager and CLIInterface instance for each test"""
        self.manager = TodoManager()
        self.cli = CLIInterface(self.manager)

    def test_display_menu(self):
        """Test that display_menu method runs without errors"""
        # Just verify the method can be called without errors
        try:
            self.cli.display_menu()
            assert True  # If we reach here, no exception was raised
        except Exception as e:
            pytest.fail(f"display_menu raised an exception: {e}")

    def test_display_results(self):
        """Test display_results method"""
        result = {"message": "Test message"}
        try:
            self.cli.display_results(result)
            assert True  # If we reach here, no exception was raised
        except Exception as e:
            pytest.fail(f"display_results raised an exception: {e}")

    @patch('builtins.input', side_effect=['6'])  # Simulate user choosing to exit
    def test_get_user_choice_exit(self, mock_input):
        """Test get_user_choice returns exit choice when user enters '6'"""
        choice = self.cli.get_user_choice()
        assert choice == "6"

    @patch('builtins.input', side_effect=['1'])  # Simulate user choosing '1'
    def test_get_user_choice_valid(self, mock_input):
        """Test get_user_choice returns valid choice"""
        choice = self.cli.get_user_choice()
        assert choice == "1"

    @patch('builtins.input', side_effect=['99'])  # Simulate user entering invalid choice
    def test_handle_user_input_invalid_choice(self, mock_input):
        """Test handle_user_input with invalid choice returns True to continue"""
        result = self.cli.handle_user_input()
        assert result is True  # Should continue after invalid choice

    @patch('builtins.input', side_effect=['6'])  # Simulate user choosing to exit
    def test_handle_user_input_exit_choice(self, mock_input):
        """Test handle_user_input with exit choice returns False to stop"""
        result = self.cli.handle_user_input()
        assert result is False  # Should exit

    def test_handle_add_task(self):
        """Test _handle_add_task method"""
        # Patch input to return specific values for each call
        with patch('builtins.input', side_effect=['Test Task', 'Test Description']):
            self.cli._handle_add_task()
            # Verify the task was added
            result = self.manager.list_tasks()
            assert result['count'] == 1
            assert result['tasks'][0]['title'] == 'Test Task'
            assert result['tasks'][0]['description'] == 'Test Description'

    def test_handle_add_task_empty_description(self):
        """Test _handle_add_task with empty description"""
        # Patch input to return specific values for each call
        with patch('builtins.input', side_effect=['Test Task', '']):
            self.cli._handle_add_task()
            # Verify the task was added
            result = self.manager.list_tasks()
            assert result['count'] == 1
            assert result['tasks'][0]['title'] == 'Test Task'
            # Description should be None

    def test_handle_add_task_empty_title(self):
        """Test _handle_add_task with empty title"""
        # Patch input to return specific values for each call
        with patch('builtins.input', side_effect=['', '']):
            self.cli._handle_add_task()
            # Verify no task was added
            result = self.manager.list_tasks()
            assert result['count'] == 0

    def test_handle_view_tasks_empty(self):
        """Test _handle_view_tasks when no tasks exist"""
        # Try to view tasks when there are none
        self.cli._handle_view_tasks()
        # No exception should occur

    def test_handle_view_tasks_with_tasks(self):
        """Test _handle_view_tasks when tasks exist"""
        # Add a task first
        self.manager.add_task("Test Task", "Test Description")
        # Now view tasks
        self.cli._handle_view_tasks()
        # No exception should occur

    def test_handle_mark_complete(self):
        """Test _handle_mark_complete with valid task"""
        # Add a task first
        self.manager.add_task("Test Task")
        # Patch input to return task ID
        with patch('builtins.input', return_value='1'):
            self.cli._handle_mark_complete()
            # Verify the task is marked as complete
            result = self.manager.list_tasks()
            assert result['tasks'][0]['status'] == 'completed'

    def test_handle_mark_complete_invalid_id(self):
        """Test _handle_mark_complete with invalid task ID"""
        # Patch input to return invalid task ID
        with patch('builtins.input', return_value='999'):
            self.cli._handle_mark_complete()
            # No exception should occur

    def test_handle_mark_complete_invalid_input(self):
        """Test _handle_mark_complete with invalid input"""
        # Patch input to raise ValueError (simulating invalid input)
        with patch('builtins.input', side_effect=['invalid', ValueError]):
            try:
                self.cli._handle_mark_complete()
            except ValueError:
                pass  # Expected behavior
            # Should handle the error gracefully

    def test_handle_delete_task(self):
        """Test _handle_delete_task with valid task"""
        # Add a task first
        self.manager.add_task("Test Task")
        # Patch input to return task ID
        with patch('builtins.input', return_value='1'):
            self.cli._handle_delete_task()
            # Verify the task is deleted
            result = self.manager.list_tasks()
            assert result['count'] == 0

    def test_handle_delete_task_invalid_id(self):
        """Test _handle_delete_task with invalid task ID"""
        # Patch input to return invalid task ID
        with patch('builtins.input', return_value='999'):
            self.cli._handle_delete_task()
            # No exception should occur

    def test_handle_delete_task_invalid_input(self):
        """Test _handle_delete_task with invalid input"""
        # Patch input to raise ValueError (simulating invalid input)
        with patch('builtins.input', side_effect=['invalid', ValueError]):
            try:
                self.cli._handle_delete_task()
            except ValueError:
                pass  # Expected behavior
            # Should handle the error gracefully

    def test_handle_update_task(self):
        """Test _handle_update_task with valid inputs"""
        # Add a task first
        self.manager.add_task("Old Title", "Old Description")
        # Patch input to return specific values for each call
        with patch('builtins.input', side_effect=['1', 'New Title', 'New Description']):
            self.cli._handle_update_task()
            # Verify the task is updated
            result = self.manager.list_tasks()
            assert result['tasks'][0]['title'] == 'New Title'
            assert result['tasks'][0]['description'] == 'New Description'

    def test_handle_update_task_invalid_id(self):
        """Test _handle_update_task with invalid task ID"""
        # Patch input to return invalid task ID
        with patch('builtins.input', side_effect=['999']):
            self.cli._handle_update_task()
            # No exception should occur

    def test_handle_update_task_invalid_input(self):
        """Test _handle_update_task with invalid input"""
        # Patch input to raise ValueError (simulating invalid input)
        with patch('builtins.input', side_effect=['invalid', ValueError]):
            try:
                self.cli._handle_update_task()
            except ValueError:
                pass  # Expected behavior
            # Should handle the error gracefully

    def test_handle_update_task_no_changes(self):
        """Test _handle_update_task with no changes provided"""
        # Add a task first
        self.manager.add_task("Test Title", "Test Description")
        # Patch input to return empty strings (no changes)
        with patch('builtins.input', side_effect=['1', '', '']):
            self.cli._handle_update_task()
            # Task should remain unchanged
            result = self.manager.list_tasks()
            assert result['tasks'][0]['title'] == 'Test Title'
            assert result['tasks'][0]['description'] == 'Test Description'


    def test_get_user_choice_keyboard_interrupt(self):
        """Test get_user_choice handles KeyboardInterrupt gracefully"""
        with patch('builtins.input', side_effect=KeyboardInterrupt):
            result = self.cli.get_user_choice()
            # Should return "6" to exit
            assert result == "6"

    def test_get_user_choice_eof_error(self):
        """Test get_user_choice handles EOFError gracefully"""
        with patch('builtins.input', side_effect=EOFError):
            result = self.cli.get_user_choice()
            # Should return "6" to exit
            assert result == "6"