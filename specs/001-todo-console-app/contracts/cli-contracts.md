# CLI Contracts: Todo Console Application

## TodoManager Service Contracts

### add_task(title: str, description: str = "") -> dict
**Purpose**: Add a new task to the todo list
**Input**:
- title (str): Required title for the task (min 1 char)
- description (str): Optional detailed description
**Output**:
- success (bool): Whether the operation succeeded
- message (str): Feedback message for user
- task_id (int): ID of the newly created task
**Errors**:
- ValueError if title is empty

### delete_task(task_id: int) -> dict
**Purpose**: Remove a task from the todo list
**Input**:
- task_id (int): ID of the task to delete
**Output**:
- success (bool): Whether the operation succeeded
- message (str): Feedback message for user
**Errors**:
- ValueError if task_id doesn't exist

### update_task(task_id: int, title: str = None, description: str = None) -> dict
**Purpose**: Update an existing task's information
**Input**:
- task_id (int): ID of the task to update
- title (str, optional): New title for the task
- description (str, optional): New description for the task
**Output**:
- success (bool): Whether the operation succeeded
- message (str): Feedback message for user
**Errors**:
- ValueError if task_id doesn't exist

### list_tasks() -> dict
**Purpose**: Retrieve all tasks in the todo list
**Output**:
- tasks (list): List of task dictionaries with id, title, description, status
- count (int): Total number of tasks

### mark_complete(task_id: int, complete: bool = True) -> dict
**Purpose**: Mark a task as complete or pending
**Input**:
- task_id (int): ID of the task to update
- complete (bool): Whether to mark as complete (True) or pending (False)
**Output**:
- success (bool): Whether the operation succeeded
- message (str): Feedback message for user
**Errors**:
- ValueError if task_id doesn't exist

## CLI Interface Contracts

### display_menu() -> None
**Purpose**: Show the main menu options to the user

### handle_user_input() -> None
**Purpose**: Process user menu selections and call appropriate manager methods

### display_results(result: dict) -> None
**Purpose**: Format and display operation results to the user