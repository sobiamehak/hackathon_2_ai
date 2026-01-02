from typing import Dict, List, Optional
from src.models.task import Task


class TodoManager:
    """
    TodoManager class encapsulating all operations (add_task, delete_task(id),
    update_task(id, title?, desc?), list_tasks(), mark_complete(id)); returns meaningful results/messages.
    """

    def __init__(self):
        """
        Initialize the TodoManager with an empty task dictionary and starting ID counter.
        """
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Dict:
        """
        Add a new task to the todo list

        Args:
            title (str): The title of the task
            description (str, optional): The description of the task. Defaults to "".

        Returns:
            Dict: Result dictionary containing success status, message, and task_id
        """
        try:
            # Validate input
            if not title or len(title.strip()) == 0:
                return {
                    "success": False,
                    "message": "Task title cannot be empty"
                }

            # Create task with auto-incremented ID
            task = Task(
                id=self.next_id,
                title=title.strip(),
                description=description.strip() if description else None
            )

            # Add to tasks dictionary
            self.tasks[self.next_id] = task

            # Prepare result
            result = {
                "success": True,
                "message": f"Task '{task.title}' added successfully with ID {self.next_id}",
                "task_id": self.next_id
            }

            # Increment next_id for the next task
            self.next_id += 1

            return result

        except ValueError as e:
            return {
                "success": False,
                "message": str(e)
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"An error occurred while adding task: {str(e)}"
            }

    def delete_task(self, task_id: int) -> Dict:
        """
        Remove a task from the todo list

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            Dict: Result dictionary containing success status and message
        """
        try:
            if task_id not in self.tasks:
                return {
                    "success": False,
                    "message": f"Task with ID {task_id} does not exist"
                }

            deleted_task = self.tasks.pop(task_id)
            return {
                "success": True,
                "message": f"Task '{deleted_task.title}' deleted successfully"
            }

        except Exception as e:
            return {
                "success": False,
                "message": f"An error occurred while deleting task: {str(e)}"
            }

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Dict:
        """
        Update an existing task's information

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task. Defaults to None.
            description (str, optional): New description for the task. Defaults to None.

        Returns:
            Dict: Result dictionary containing success status and message
        """
        try:
            if task_id not in self.tasks:
                return {
                    "success": False,
                    "message": f"Task with ID {task_id} does not exist"
                }

            task = self.tasks[task_id]

            # Update fields if provided
            if title is not None:
                title = title.strip()
                if not title:
                    return {
                        "success": False,
                        "message": "Task title cannot be empty"
                    }
                task.title = title

            if description is not None:
                task.description = description.strip() if description else None

            return {
                "success": True,
                "message": f"Task ID {task_id} updated successfully"
            }

        except Exception as e:
            return {
                "success": False,
                "message": f"An error occurred while updating task: {str(e)}"
            }

    def list_tasks(self) -> Dict:
        """
        Retrieve all tasks in the todo list

        Returns:
            Dict: Dictionary containing list of tasks and count
        """
        try:
            # Convert tasks to list of dictionaries for easy display
            task_list = []
            for task_id, task in self.tasks.items():
                task_dict = {
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "status": task.status
                }
                task_list.append(task_dict)

            return {
                "tasks": task_list,
                "count": len(task_list)
            }

        except Exception as e:
            return {
                "tasks": [],
                "count": 0,
                "error": f"An error occurred while listing tasks: {str(e)}"
            }

    def mark_complete(self, task_id: int, complete: bool = True) -> Dict:
        """
        Mark a task as complete or pending

        Args:
            task_id (int): The ID of the task to update
            complete (bool, optional): Whether to mark as complete (True) or pending (False). Defaults to True.

        Returns:
            Dict: Result dictionary containing success status and message
        """
        try:
            if task_id not in self.tasks:
                return {
                    "success": False,
                    "message": f"Task with ID {task_id} does not exist"
                }

            task = self.tasks[task_id]
            task.status = "completed" if complete else "pending"

            status_text = "completed" if complete else "pending"
            return {
                "success": True,
                "message": f"Task '{task.title}' marked as {status_text}"
            }

        except Exception as e:
            return {
                "success": False,
                "message": f"An error occurred while marking task as {'complete' if complete else 'pending'}: {str(e)}"
            }