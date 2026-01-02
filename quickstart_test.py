from src.services.todo_manager import TodoManager
from src.cli.cli_interface import CLIInterface

def quickstart_validation():
    """
    Run quickstart validation to ensure application works as expected
    """
    print("Running quickstart validation...")

    # Create the TodoManager instance
    todo_manager = TodoManager()

    # Create the CLI interface
    cli = CLIInterface(todo_manager)

    # Test adding a task
    result = todo_manager.add_task("Test task for validation", "This is a test description")
    print(f"Add task result: {result}")
    assert result["success"] == True, "Add task should succeed"

    # Test listing tasks
    result = todo_manager.list_tasks()
    print(f"List tasks result: {result}")
    assert result["count"] == 1, "Should have 1 task"
    assert result["tasks"][0]["title"] == "Test task for validation"

    # Test updating the task
    result = todo_manager.update_task(1, title="Updated test task")
    print(f"Update task result: {result}")
    assert result["success"] == True, "Update task should succeed"

    # Verify the update
    result = todo_manager.list_tasks()
    assert result["tasks"][0]["title"] == "Updated test task"

    # Test marking as complete
    result = todo_manager.mark_complete(1, complete=True)
    print(f"Mark complete result: {result}")
    assert result["success"] == True, "Mark complete should succeed"

    # Verify the status change
    result = todo_manager.list_tasks()
    assert result["tasks"][0]["status"] == "completed"

    # Test deleting the task
    result = todo_manager.delete_task(1)
    print(f"Delete task result: {result}")
    assert result["success"] == True, "Delete task should succeed"

    # Verify the deletion
    result = todo_manager.list_tasks()
    assert result["count"] == 0, "Should have 0 tasks after deletion"

    print("All quickstart validation tests passed!")

if __name__ == "__main__":
    quickstart_validation()