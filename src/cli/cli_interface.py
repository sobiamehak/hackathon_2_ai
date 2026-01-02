from typing import Dict, Any
from src.services.todo_manager import TodoManager


class CLIInterface:
    """
    Interactive loop: display menu, handle input, invoke manager, provide feedback (e.g., "Task 3 marked complete!").
    """

    def __init__(self, todo_manager: TodoManager):
        """
        Initialize the CLIInterface with a TodoManager instance.

        Args:
            todo_manager (TodoManager): The TodoManager instance to interact with
        """
        self.todo_manager = todo_manager

    def display_menu(self) -> None:
        """
        Show the main menu options to the user
        """
        print("\n" + "="*40)
        print("TODO APPLICATION - MAIN MENU")
        print("="*40)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Mark Task as Complete")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """
        Get user's menu choice

        Returns:
            str: The user's menu choice
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting application...")
            return "6"  # Return exit choice

    def handle_user_input(self) -> bool:
        """
        Process user menu selections and call appropriate manager methods

        Returns:
            bool: True to continue, False to exit
        """
        choice = self.get_user_choice()

        if choice == "1":
            self._handle_add_task()
        elif choice == "2":
            self._handle_view_tasks()
        elif choice == "3":
            self._handle_mark_complete()
        elif choice == "4":
            self._handle_update_task()
        elif choice == "5":
            self._handle_delete_task()
        elif choice == "6":
            print("Thank you for using the Todo Application. Goodbye!")
            return False  # Exit the application
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

        return True  # Continue the application

    def _handle_add_task(self) -> None:
        """
        Handle adding a new task
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Task title cannot be empty.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:
            description = ""

        result = self.todo_manager.add_task(title, description)
        print(f"\n{result['message']}")

    def _handle_view_tasks(self) -> None:
        """
        Handle viewing all tasks
        """
        print("\n--- All Tasks ---")
        result = self.todo_manager.list_tasks()

        if result.get('error'):
            print(f"Error: {result['error']}")
            return

        if result['count'] == 0:
            print("No tasks found.")
            return

        tasks = result['tasks']
        for task in tasks:
            status_icon = "✓" if task['status'] == 'completed' else "○"
            print(f"{status_icon} [{task['id']}] {task['title']}")
            if task['description']:
                print(f"    Description: {task['description']}")
            print()

    def _handle_mark_complete(self) -> None:
        """
        Handle marking a task as complete
        """
        print("\n--- Mark Task as Complete ---")

        if self.todo_manager.list_tasks()['count'] == 0:
            print("No tasks available to mark as complete.")
            return

        try:
            task_id = int(input("Enter task ID to mark as complete: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        result = self.todo_manager.mark_complete(task_id, complete=True)
        print(f"\n{result['message']}")

    def _handle_update_task(self) -> None:
        """
        Handle updating a task
        """
        print("\n--- Update Task ---")

        if self.todo_manager.list_tasks()['count'] == 0:
            print("No tasks available to update.")
            return

        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        # Check if task exists
        tasks = self.todo_manager.list_tasks()['tasks']
        task_exists = any(task['id'] == task_id for task in tasks)
        if not task_exists:
            print(f"Task with ID {task_id} does not exist.")
            return

        title = input(f"Enter new title (current: '{tasks[0]['title']}' if exists, press Enter to keep current): ").strip()
        description = input("Enter new description (press Enter to keep current): ").strip()

        # Prepare update parameters
        update_params = {}
        if title:
            update_params['title'] = title
        if description:
            update_params['description'] = description

        if not update_params:
            print("No changes provided. Task not updated.")
            return

        result = self.todo_manager.update_task(task_id, **update_params)
        print(f"\n{result['message']}")

    def _handle_delete_task(self) -> None:
        """
        Handle deleting a task
        """
        print("\n--- Delete Task ---")

        if self.todo_manager.list_tasks()['count'] == 0:
            print("No tasks available to delete.")
            return

        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        result = self.todo_manager.delete_task(task_id)
        print(f"\n{result['message']}")

    def display_results(self, result: Dict[str, Any]) -> None:
        """
        Format and display operation results to the user

        Args:
            result (Dict[str, Any]): The result dictionary to display
        """
        print(f"\n{result['message']}")