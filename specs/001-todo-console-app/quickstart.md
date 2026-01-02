# Quickstart Guide: Todo Console Application

## Getting Started

### Prerequisites
- Python 3.13+ installed on your system
- No additional packages required (using standard library only)

### Running the Application

1. **Clone or access the project files**
2. **Navigate to the project root directory**
3. **Run the application**:
   ```bash
   python main.py
   ```

### Basic Usage

1. **Launch the application**: Run `python main.py` to start the console application
2. **Follow the menu prompts**: The application will display a menu with available options
3. **Perform operations**:
   - Add a new task by selecting option 1 and entering task details
   - View all tasks by selecting option 2
   - Mark a task as complete by selecting option 3 and providing the task ID
   - Update a task by selecting option 4 and providing the task ID and new details
   - Delete a task by selecting option 5 and providing the task ID
   - Exit the application by selecting option 6

### Example Workflow

1. Start the application: `python main.py`
2. Add a task: Select option 1, enter "Buy groceries" as title
3. View tasks: Select option 2 to see your task list
4. Mark task as complete: Select option 3, enter task ID
5. Exit: Select option 6 when finished

### Running Tests

To run the unit tests:
```bash
pytest tests/
```

To run with coverage:
```bash
pytest --cov=src tests/
```

## Architecture Overview

The application follows a modular design:

- **src/models/task.py**: Contains the Task dataclass definition
- **src/services/todo_manager.py**: Contains the TodoManager class with all business logic
- **src/cli/cli_interface.py**: Contains the CLI interface logic
- **src/main.py**: Application entry point that orchestrates components

This design allows for easy testing and future extensibility as required by the project constitution.