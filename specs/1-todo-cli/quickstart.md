# Todo CLI Quickstart Guide

## Prerequisites

- Python 3.13+ installed
- `uv` package manager installed

## Setup

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Run the application:**
   ```bash
   uv run python -m src.main
   ```

3. **Alternative run command:**
   ```bash
   python -m src.main
   ```

## Project Structure

```
src/
├── main.py                 # Application entry point and CLI interface
├── models/
│   └── task.py            # Task data model
├── services/
│   └── task_service.py    # Task business logic
├── storage/
│   └── in_memory_storage.py  # In-memory storage implementation
└── utils/
    └── validators.py       # Input validation utilities
```

## Running Tests

```bash
# If tests are implemented
uv run python -m pytest
```

## Development Commands

```bash
# Install dependencies
uv sync

# Run the application
uv run python -m src.main

# Run with debugging
python -m pdb -m src.main
```

## Key Components

### Task Model
- Defines the structure of a task with ID, title, description, and completion status
- Uses dataclass for clean, readable code

### In-Memory Storage
- Dictionary-based storage for tasks
- Handles ID auto-increment
- Provides CRUD operations

### Task Service
- Implements all 5 core business operations
- Validates inputs before storage operations
- Handles task retrieval and filtering

### CLI Interface
- Interactive menu system with options 0-5
- Input validation and error handling
- Formatted output display

## First Run

1. Ensure Python 3.13+ and uv are installed
2. Navigate to the project directory
3. Run `uv sync` to install dependencies (though this project uses only standard library)
4. Run `uv run python -m src.main` to start the application
5. Use the menu options to interact with tasks:
   - 1: Add Task
   - 2: View Tasks
   - 3: Update Task
   - 4: Delete Task
   - 5: Mark Complete
   - 0: Exit