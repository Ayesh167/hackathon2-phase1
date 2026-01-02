# The Evolution of Todo - Phase I

A minimal, functional command-line todo list application that stores all tasks exclusively in memory. The application demonstrates the five core todo operations in an interactive console session, emphasizing clean code and proper structure as preparation for future evolution phases.

## Features

- Add tasks with title and optional description
- View all tasks with clear status indicators
- Update task details by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID

## Setup

1. Clone the repository
2. Create a virtual environment: `uv venv`
3. Activate the virtual environment
4. Run the application: `python src/main.py`

## Usage

Run the application interactively and follow the menu prompts to manage your tasks:

```
python src/main.py
```

The application provides a menu-driven interface with the following options:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

## Testing

Run the unit and integration tests:

```
python -m unittest discover -s tests -p "test_*.py" -v
```

## Architecture

The application follows a modular design:

- `src/tasks.py`: Data model and task operations
- `src/cli.py`: Command-line interface logic
- `src/utils.py`: Utility functions
- `src/main.py`: Application entry point