
[![Open in Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/sobiamehak/hackathon_2_ai?quickstart=1)


# In-Memory Console Todo App (Phase I)

A clean, modular, and fully tested console-based Todo application built with **pure Python 3** (standard library only). Designed as a strong foundation for hackathon submissions and future phased evolution (e.g., file persistence, web UI, advanced features).

## Features

- Add new tasks with title and description
- View all tasks in a clear formatted list
- Update task title or description
- Mark tasks as completed
- Delete tasks by ID
- Interactive menu-driven interface
- Auto-incrementing task IDs
- Meaningful feedback messages for all operations
- Comprehensive unit tests with 100% coverage of core logic

Task model includes:
- `id` (int)
- `title` (str)
- `description` (str)
- `status` ("pending" or "completed")

## Project Structure
todo-app/
├── src/
│   └── todo/
│       ├── init.py
│       ├── models.py      # Task dataclass
│       ├── manager.py     # Core TodoManager logic
│       └── cli.py         # Console interface
├── tests/
│   └── test_manager.py    # pytest suite (100% coverage)
├── main.py                    # Entry point
├── pyproject.toml             # Black, Ruff, pytest config
└── README.md


## Installation & Setup

```bash
git clone https://github.com/your-username/todo-app.git
cd todo-app

pip install pytest pytest-cov black ruff

python main.py

Todo App Menu:
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task as Complete
5. Delete Task
6. Exit
Choose an option:

pytest tests/ -v

pytest --cov=src/todo/manager tests/

Future Phases (Planned Extensions)

File-based persistence (JSON)
Priority, tags, due dates
Search/filter/sort
Web or GUI interface
More advanced testing (integration, CLI)

This Phase I version is intentionally minimal, clean, and highly extensible — perfect for hackathon judging and progressive development.
