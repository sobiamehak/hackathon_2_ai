# Data Model: Todo Console Application

## Task Entity

### Fields
- **id**: `int` - Unique identifier for the task, auto-incremented
- **title**: `str` - Title/description of the task
- **description**: `str` - Optional detailed description of the task (nullable)
- **status**: `str` - Current status of the task, either "pending" or "completed"
- **created_at**: `datetime` - Timestamp when the task was created

### Validation Rules
- **id**: Must be unique and positive integer
- **title**: Required field, minimum 1 character
- **description**: Optional, can be empty
- **status**: Must be either "pending" or "completed"
- **created_at**: Automatically set when task is created, read-only

### State Transitions
- **pending → completed**: When user marks task as complete
- **completed → pending**: When user unmarks task as complete

## Todo List Container

### Structure
- **tasks**: `List[Task]` - In-memory list of all tasks
- **next_id**: `int` - Counter for auto-incrementing task IDs

### Constraints
- **Uniqueness**: Each task must have a unique ID
- **Ordering**: Tasks displayed in order of creation (FIFO)
- **Immutability**: Task ID and creation timestamp cannot be modified after creation