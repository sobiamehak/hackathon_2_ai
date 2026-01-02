import pytest
from src.services.todo_manager import TodoManager


class TestTodoManager:
    """
    Unit tests for TodoManager functionality
    """

    def setup_method(self):
        """Set up a fresh TodoManager instance for each test"""
        self.manager = TodoManager()

    def test_add_task_success(self):
        """Test adding a task successfully"""
        result = self.manager.add_task("Test task")

        assert result["success"] is True
        assert "added successfully" in result["message"]
        assert result["task_id"] == 1
        assert len(self.manager.tasks) == 1
        assert self.manager.tasks[1].title == "Test task"

    def test_add_task_with_description(self):
        """Test adding a task with description"""
        result = self.manager.add_task("Test task", "Test description")

        assert result["success"] is True
        assert self.manager.tasks[1].description == "Test description"

    def test_add_task_empty_title(self):
        """Test adding a task with empty title fails"""
        result = self.manager.add_task("")

        assert result["success"] is False
        assert "cannot be empty" in result["message"]

    def test_add_task_whitespace_title(self):
        """Test adding a task with whitespace-only title fails"""
        result = self.manager.add_task("   ")

        assert result["success"] is False
        assert "cannot be empty" in result["message"]

    def test_list_tasks_empty(self):
        """Test listing tasks when no tasks exist"""
        result = self.manager.list_tasks()

        assert result["count"] == 0
        assert result["tasks"] == []

    def test_list_tasks_with_tasks(self):
        """Test listing tasks when tasks exist"""
        # Add a few tasks
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2", "Description for task 2")

        result = self.manager.list_tasks()

        assert result["count"] == 2
        assert len(result["tasks"]) == 2
        assert result["tasks"][0]["title"] == "Task 1"
        assert result["tasks"][1]["title"] == "Task 2"
        assert result["tasks"][1]["description"] == "Description for task 2"

    def test_delete_task_success(self):
        """Test deleting a task successfully"""
        # Add a task first
        self.manager.add_task("Test task")

        result = self.manager.delete_task(1)

        assert result["success"] is True
        assert "deleted successfully" in result["message"]
        assert len(self.manager.tasks) == 0

    def test_delete_task_not_exists(self):
        """Test deleting a non-existent task fails"""
        result = self.manager.delete_task(999)

        assert result["success"] is False
        assert "does not exist" in result["message"]

    def test_update_task_success(self):
        """Test updating a task successfully"""
        # Add a task first
        self.manager.add_task("Original task", "Original description")

        result = self.manager.update_task(1, title="Updated task")

        assert result["success"] is True
        assert "updated successfully" in result["message"]
        assert self.manager.tasks[1].title == "Updated task"
        assert self.manager.tasks[1].description == "Original description"

    def test_update_task_not_exists(self):
        """Test updating a non-existent task fails"""
        result = self.manager.update_task(999, title="Updated task")

        assert result["success"] is False
        assert "does not exist" in result["message"]

    def test_mark_complete_success(self):
        """Test marking a task as complete"""
        # Add a task first
        self.manager.add_task("Test task")

        result = self.manager.mark_complete(1, complete=True)

        assert result["success"] is True
        assert "marked as complete" in result["message"]
        assert self.manager.tasks[1].status == "completed"

    def test_mark_pending_success(self):
        """Test marking a task as pending"""
        # Add a task first and mark as complete
        self.manager.add_task("Test task")
        self.manager.mark_complete(1, complete=True)

        result = self.manager.mark_complete(1, complete=False)

        assert result["success"] is True
        assert "marked as pending" in result["message"]
        assert self.manager.tasks[1].status == "pending"

    def test_mark_complete_not_exists(self):
        """Test marking a non-existent task fails"""
        result = self.manager.mark_complete(999)

        assert result["success"] is False
        assert "does not exist" in result["message"]

    def test_update_task_title_only(self):
        """Test updating only the title of a task"""
        # Add a task first
        self.manager.add_task("Original task", "Original description")

        result = self.manager.update_task(1, title="Updated task")

        assert result["success"] is True
        assert self.manager.tasks[1].title == "Updated task"
        assert self.manager.tasks[1].description == "Original description"  # Should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task"""
        # Add a task first
        self.manager.add_task("Original task", "Original description")

        result = self.manager.update_task(1, description="Updated description")

        assert result["success"] is True
        assert self.manager.tasks[1].title == "Original task"  # Should remain unchanged
        assert self.manager.tasks[1].description == "Updated description"

    def test_update_task_empty_title(self):
        """Test that updating with empty title fails"""
        # Add a task first
        self.manager.add_task("Original task")

        result = self.manager.update_task(1, title="   ")

        assert result["success"] is False
        assert "cannot be empty" in result["message"]
        assert self.manager.tasks[1].title == "Original task"  # Should remain unchanged

    def test_delete_task_success(self):
        """Test that deleting a task works correctly"""
        # Add a task first
        self.manager.add_task("Task to delete")

        result = self.manager.delete_task(1)

        assert result["success"] is True
        assert len(self.manager.tasks) == 0

    def test_delete_task_not_exists(self):
        """Test that deleting a non-existent task fails gracefully"""
        result = self.manager.delete_task(999)

        assert result["success"] is False
        assert "does not exist" in result["message"]

    def test_mark_complete_false(self):
        """Test marking a task as pending (not complete)"""
        # Add a task first and mark as complete
        self.manager.add_task("Test task")
        self.manager.mark_complete(1, complete=True)

        # Mark as pending
        result = self.manager.mark_complete(1, complete=False)

        assert result["success"] is True
        assert "marked as pending" in result["message"]
        assert self.manager.tasks[1].status == "pending"

