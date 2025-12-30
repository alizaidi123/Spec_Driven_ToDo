# Todo CLI Application

A command-line todo application that stores tasks in memory only, providing basic task management functionality through an interactive menu system.

## Features

The Todo CLI Application implements exactly 5 core features:

1. **Add Task** - Create new todo items with descriptions
2. **View Tasks** - Display all current todo items with status (all/completed/pending)
3. **Update Task** - Modify existing todo item titles and/or descriptions
4. **Delete Task** - Remove todo items from the list (with confirmation)
5. **Mark Task Complete** - Update the completion status of todo items

## Technology Stack

- **Language**: Python 3.13+
- **Package Manager**: uv
- **Architecture**: Clean architecture under `/src` directory
- **Persistence**: In-memory only (no database, no file persistence)
- **Interface**: Interactive CLI menu

## Prerequisites

- Python 3.13+
- uv package manager

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the application:
```bash
uv run python -m todo_cli
```

The application provides an interactive menu with the following options:
- 1: Add Task
- 2: View Tasks
- 3: Update Task
- 4: Delete Task
- 5: Mark Complete
- 0: Exit

## Architecture

The application follows a clean architecture pattern with clear separation of concerns:

- **Presentation Layer**: Interactive CLI interface in `src/todo_cli/__main__.py`
- **Domain Layer**: Task data model in `src/todo_cli/models/task.py`
- **Application Layer**: Business logic in `src/todo_cli/services/task_service.py`
- **Infrastructure**: In-memory storage in `src/todo_cli/storage/in_memory_storage.py`

## Development

To run tests:
```bash
uv run python -m pytest
```

To run the application in development mode:
```bash
uv run python -m todo_cli
```

## License

This project is open source and available under the [MIT License](LICENSE).