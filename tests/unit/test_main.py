import pytest
from unittest.mock import patch, MagicMock
import sys
from io import StringIO
import src.main


class TestMain:
    """
    Unit tests for main.py to improve coverage
    """

    @patch('src.main.CLIInterface')
    @patch('src.main.TodoManager')
    def test_main_function_runs(self, mock_todo_manager, mock_cli_interface):
        """Test that main function runs without errors"""
        # Create mock instances
        mock_todo_manager_instance = MagicMock()
        mock_cli_interface_instance = MagicMock()

        mock_todo_manager.return_value = mock_todo_manager_instance
        mock_cli_interface.return_value = mock_cli_interface_instance

        # Mock the CLI interface behavior to return False after one cycle to exit
        mock_cli_interface_instance.handle_user_input.side_effect = [False]

        # Run the main function
        src.main.main()

        # Verify that TodoManager and CLIInterface were instantiated
        mock_todo_manager.assert_called_once()
        mock_cli_interface.assert_called_once()

        # Verify that the CLI methods were called appropriately
        mock_cli_interface_instance.display_menu.assert_called()
        mock_cli_interface_instance.handle_user_input.assert_called()

    @patch('builtins.print')
    @patch('src.main.CLIInterface')
    @patch('src.main.TodoManager')
    def test_main_function_with_keyboard_interrupt(self, mock_todo_manager, mock_cli_interface, mock_print):
        """Test that main function handles KeyboardInterrupt gracefully"""
        # Create mock instances
        mock_todo_manager_instance = MagicMock()
        mock_cli_interface_instance = MagicMock()

        mock_todo_manager.return_value = mock_todo_manager_instance
        mock_cli_interface.return_value = mock_cli_interface_instance

        # Make handle_user_input raise KeyboardInterrupt
        mock_cli_interface_instance.handle_user_input.side_effect = KeyboardInterrupt()

        # Run the main function
        src.main.main()

        # Verify that the KeyboardInterrupt was handled and appropriate message was printed
        mock_print.assert_called()