import pytest
from src.services.todo_manager import TodoManager
from src.cli.cli_interface import CLIInterface


class TestCLIFlow:
    """
    Integration tests for CLI flow operations
    """

    def setup_method(self):
        """Set up a fresh TodoManager and CLIInterface instance for each test"""
        self.manager = TodoManager()
        self.cli = CLIInterface(self.manager)

    def test_add_and_view_task_flow(self):
        """Integration test for add/view task flow"""
        # Add a task
        add_result = self.manager.add_task("Integration test task", "Test description")

        assert add_result["success"] is True
        assert "added successfully" in add_result["message"]
        assert self.manager.tasks[1].title == "Integration test task"
        assert self.manager.tasks[1].description == "Test description"

        # List tasks to verify it's there
        list_result = self.manager.list_tasks()

        assert list_result["count"] == 1
        assert len(list_result["tasks"]) == 1
        assert list_result["tasks"][0]["title"] == "Integration test task"
        assert list_result["tasks"][0]["description"] == "Test description"
        assert list_result["tasks"][0]["status"] == "pending"

    def test_add_update_view_flow(self):
        """Integration test for add/update/view flow"""
        # Add a task
        add_result = self.manager.add_task("Original task", "Original description")
        assert add_result["success"] is True

        # Update the task
        update_result = self.manager.update_task(1, title="Updated task", description="Updated description")
        assert update_result["success"] is True

        # Verify the update by listing tasks
        list_result = self.manager.list_tasks()
        assert list_result["count"] == 1
        assert list_result["tasks"][0]["title"] == "Updated task"
        assert list_result["tasks"][0]["description"] == "Updated description"

    def test_add_mark_complete_view_flow(self):
        """Integration test for add/mark complete/view flow"""
        # Add a task
        add_result = self.manager.add_task("Task to complete")
        assert add_result["success"] is True

        # Mark as complete
        mark_result = self.manager.mark_complete(1, complete=True)
        assert mark_result["success"] is True

        # Verify status by listing tasks
        list_result = self.manager.list_tasks()
        assert list_result["count"] == 1
        assert list_result["tasks"][0]["status"] == "completed"

    def test_add_delete_flow(self):
        """Integration test for add/delete flow"""
        # Add a task
        add_result = self.manager.add_task("Task to delete")
        assert add_result["success"] is True
        assert len(self.manager.tasks) == 1

        # Delete the task
        delete_result = self.manager.delete_task(1)
        assert delete_result["success"] is True

        # Verify deletion by listing tasks
        list_result = self.manager.list_tasks()
        assert list_result["count"] == 0
        assert len(list_result["tasks"]) == 0