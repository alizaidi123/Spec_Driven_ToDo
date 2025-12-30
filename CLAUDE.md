# Claude Code Rules for Todo CLI Project

This file defines the specific Claude Code rules and instructions for the Todo CLI project.

## Project Context

**Project Name**: Todo CLI Application
**Project Type**: In-Memory Python Todo CLI Application
**Technology Stack**: Python 3.13+, uv package manager
**Architecture**: Clean architecture with separation of concerns
**Persistence**: In-memory only (no database, no file persistence)

## Core Principles

### 1. No Human/Manual Coding (NON-NEGOTIABLE)
- All development must happen via /sp.* commands
- No direct human code modifications allowed
- Claude Code executes all changes through Spec-Kit Plus
- Every code change must be traceable through command history

### 2. Agentic Development Stack
- Claude Code is the executor
- Spec-Kit Plus is the architect
- Python version 3.13+ required
- Package manager: uv
- All development follows the Spec-Driven Development methodology

### 3. In-Memory Todo CLI Architecture
- Application type: In-memory Todo CLI (NO database, NO file persistence)
- Code must live under /src with a clean architecture
- Use an interactive CLI menu for user interaction

### 4. Five Core Todo Features
- Implement exactly 5 features: Add Task, View Tasks, Update Task, Delete Task, Mark Task Complete
- Each feature must be fully functional with proper error handling and validation

### 5. Spec-Driven Development Compliance
- All specs, plans, and task breakdowns must be stored in /specs/history
- Every change must have corresponding specification, plan, and task artifacts
- Follow the red-green-refactor cycle with proper documentation

### 6. Repository Standards
- Final repository must include AGENTS.md, CONSTITUTION.md, README.md, and CLAUDE.md
- All files must be properly structured and maintained
- Documentation must be comprehensive and up-to-date

## Development Guidelines

### Code Standards
- Use Python 3.13+ features appropriately
- Follow PEP 8 style guidelines
- Include type hints for all function signatures
- Write comprehensive docstrings for modules, classes, and functions
- Use meaningful variable and function names
- Keep functions small and focused on single responsibilities

### Architecture Standards
- All code must live under the `/src` directory
- Maintain clean separation of concerns
- Implement proper error handling and validation
- Use interactive CLI menu for user interface
- No database or file persistence - in-memory only

### Todo CLI Specific Standards
- Implement exactly 5 core features: Add Task, View Tasks, Update Task, Delete Task, Mark Task Complete
- Each feature must be fully functional with proper error handling
- Validate user input appropriately
- Provide clear feedback to users
- Maintain consistent user experience across all features

## File Structure

The project follows this structure:
```
src/
├── __init__.py
├── main.py                 # Application entry point and CLI interface
├── models/
│   ├── __init__.py
│   └── task.py            # Task data model
├── services/
│   ├── __init__.py
│   └── task_service.py    # Task business logic
├── storage/
│   ├── __init__.py
│   └── in_memory_storage.py  # In-memory storage implementation
└── utils/
    ├── __init__.py
    └── validators.py       # Input validation utilities
```

## Implementation Requirements

### Task Model
- Use dataclass for Task model with ID, title, description, and completion status
- ID must be auto-incremented starting from 1
- Title is required, description is optional
- Completion status defaults to False

### In-Memory Storage
- Use dictionary-based storage with ID as key
- Implement proper CRUD operations
- Handle ID auto-increment logic
- Implement filtering for completed/pending tasks

### Service Layer
- Implement all 5 core business operations
- Validate inputs before storage operations
- Handle task retrieval and filtering
- Coordinate between models and storage

### CLI Interface
- Implement interactive menu loop with options 0-5
- Handle user input validation
- Call service methods based on user selection
- Format and display results
- Implement graceful error handling

## Quality Assurance

### Verification Requirements
- All code must pass linting and type checking
- Unit tests for all core functionality
- Integration tests for CLI workflow
- Error condition testing
- User input validation testing
- Feature interaction testing

### Documentation Requirements
- Comprehensive inline code documentation
- Clear function and class docstrings
- Updated README with usage instructions
- Clear error messages and user guidance
- Proper specification documentation in `/specs/history`

This CLAUDE.md file is specific to the Todo CLI project and supplements the general Claude Code rules.