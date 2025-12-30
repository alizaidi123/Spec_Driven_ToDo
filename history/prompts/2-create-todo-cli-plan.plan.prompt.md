---
id: 2
title: create-todo-cli-plan
stage: plan
date: 2025-12-28
surface: agent
model: Claude Sonnet 4.5
feature: 1-todo-cli
branch: 1-todo-cli
user: user
command: /sp.plan
labels: [planning, architecture, todo, cli]
links:
  spec: specs/1-todo-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-todo-cli/plan.md
 - specs/1-todo-cli/data-model.md
 - specs/1-todo-cli/contracts/task-api-contract.md
 - specs/1-todo-cli/quickstart.md
tests:
 - specs/1-todo-cli/checklists/requirements.md
---

## Prompt

Generate a detailed technical plan for the Todo CLI app.

Include:
- Folder and module structure under /src
- Task data model
- In-memory storage strategy
- Service layer responsibilities
- CLI menu flow
- Input validation and error handling
- uv setup and run commands
- Verification steps for each phase

Ensure alignment with AGENTS.md and CONSTITUTION.md.

## Response snapshot

# Todo CLI Implementation Plan

## Technical Context

**Project**: In-Memory Python Todo CLI Application
**Technology Stack**: Python 3.13+, uv package manager
**Architecture**: Clean architecture with separation of concerns
**Storage**: In-memory only, no persistence
**Interface**: Interactive command-line menu

**Core Components**:
- Task data model with ID, title, description, and completion status
- In-memory storage using Python data structures
- Service layer for business logic
- CLI interface for user interaction
- Input validation and error handling

## Architecture Overview

The application will follow a clean architecture pattern with the following layers:
1. **Presentation Layer**: CLI interface handling user input/output
2. **Application Layer**: Service layer implementing business logic
3. **Domain Layer**: Task data model and core entities
4. **Infrastructure Layer**: In-memory storage implementation

## Constitution Check

This implementation plan aligns with the project constitution:

- ✅ **No Human/Manual Coding**: All development will happen via /sp.* commands
- ✅ **Agentic Development Stack**: Claude Code as executor, Spec-Kit Plus as architect
- ✅ **In-Memory Todo CLI Architecture**: Application will be in-memory with CLI interface
- ✅ **Five Core Todo Features**: All 5 features (Add, View, Update, Delete, Mark Complete) will be implemented
- ✅ **Spec-Driven Development Compliance**: Plan follows spec and will generate task artifacts
- ✅ **Repository Standards**: All required files will be maintained

## Design Constraints

- Python 3.13+ compatibility required
- No external dependencies beyond standard library for core functionality
- In-memory storage only (no file/database persistence)
- Clean, readable code with type hints
- Proper error handling without application crashes
- Interactive menu system with the specified options

## Phase 0: Research & Analysis

### Research Tasks Completed

**Decision**: Use Python dataclasses for Task model
**Rationale**: Provides clean, readable code with automatic method generation and type hints support
**Alternatives considered**: Regular classes, named tuples, Pydantic models

**Decision**: Use dictionary for in-memory storage with ID as key
**Rationale**: Provides O(1) lookup time and simple implementation
**Alternatives considered**: List with linear search, custom storage class

**Decision**: Use standard input/output for CLI interface
**Rationale**: Native Python functionality, no external dependencies needed
**Alternatives considered**: Rich library, Click framework

## Phase 1: Data Model & Contracts

### Data Model (data-model.md)

#### Task Entity
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
```

**Fields**:
- `id`: Unique integer identifier (auto-incremented)
- `title`: Required string (task name/description)
- `description`: Optional string (additional task details)
- `completed`: Boolean (completion status)
- `created_at`: DateTime (timestamp of creation)

**Validation Rules**:
- ID must be a positive integer
- Title must not be empty or None
- Description can be None or non-empty string

### Storage Contract
- In-memory storage using a dictionary with ID as key and Task object as value
- Auto-increment ID starting from 1
- Thread-safe operations (if needed for future extensions)

## Phase 2: System Architecture

### Folder Structure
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

### Component Responsibilities

#### Task Model (`src/models/task.py`)
- Defines the Task data structure
- Implements data validation
- Provides helper methods for task manipulation

#### In-Memory Storage (`src/storage/in_memory_storage.py`)
- Manages the dictionary-based storage
- Provides CRUD operations for tasks
- Handles ID auto-increment
- Implements thread-safe operations if needed

#### Task Service (`src/services/task_service.py`)
- Implements business logic for all 5 features
- Validates inputs before storage operations
- Handles task retrieval and filtering
- Coordinates between models and storage

#### CLI Interface (`src/main.py`)
- Implements the interactive menu loop
- Handles user input and command parsing
- Calls appropriate service methods
- Formats and displays output to users
- Implements error handling and graceful input validation

#### Validators (`src/utils/validators.py`)
- Input validation functions
- Error message formatting
- Type checking utilities

## Phase 3: Implementation Plan

### Module Details

#### 1. Task Model (`src/models/task.py`)
- Define Task dataclass with validation
- Implement completion status methods
- Add string representation for display

#### 2. In-Memory Storage (`src/storage/in_memory_storage.py`)
- Initialize storage dictionary
- Implement add_task, get_task, update_task, delete_task, list_tasks
- Handle ID auto-increment logic
- Implement methods for filtering tasks (completed/pending)

#### 3. Task Service (`src/services/task_service.py`)
- Implement add_task with validation
- Implement list_tasks with filtering options
- Implement update_task with ID validation
- Implement delete_task with confirmation
- Implement mark_complete with ID validation
- Add error handling and validation

#### 4. CLI Interface (`src/main.py`)
- Implement main menu loop with options 0-5
- Handle user input validation
- Call service methods based on user selection
- Format and display results
- Implement graceful error handling

#### 5. Utilities (`src/utils/validators.py`)
- Input validation functions
- Error formatting utilities
- Type checking helpers

## Phase 4: Integration Strategy

### Service Layer Integration
- TaskService will depend on InMemoryStorage for data operations
- TaskService will validate inputs before calling storage methods
- CLI interface will depend on TaskService for all business operations

### Error Handling Strategy
- Input validation at CLI level
- ID existence validation in service layer
- Graceful error messages without application crashes
- Confirmation prompts for destructive operations

## Phase 5: Verification Steps

### Unit Testing Strategy
- Test each service method in isolation
- Test storage operations
- Test input validation functions
- Test error handling scenarios

### Integration Testing Strategy
- Test end-to-end functionality
- Test the CLI interface with various inputs
- Test all 5 core features
- Test error scenarios and invalid inputs

### Acceptance Criteria Verification
- All 5 features work correctly
- Application handles invalid inputs gracefully
- Menu system works as specified
- No crashes during normal or error usage
- Data validation works properly

## Phase 6: Deployment & Run Configuration

### uv Setup
Create `pyproject.toml`:
```toml
[project]
name = "todo-cli"
version = "0.1.0"
description = "In-memory todo CLI application"
requires-python = ">=3.13"
dependencies = []

[project.scripts]
todo-cli = "src.main:main"
```

### Run Commands
- `uv sync` - Install dependencies
- `uv run python -m src.main` - Run the application
- `uv run python -m pytest` - Run tests

## Risk Analysis

### Technical Risks
- Memory usage with large numbers of tasks (mitigated by in-memory design)
- Thread safety (not critical for CLI application)

### Implementation Risks
- Input validation complexity (mitigated by dedicated validator module)
- Error handling completeness (mitigated by comprehensive testing)

## Success Metrics

### Functional Metrics
- All 5 features implement as specified
- 100% of invalid inputs handled gracefully
- Proper ID validation for update/delete/complete operations

### Quality Metrics
- Clean, readable code with type hints
- Proper separation of concerns
- Comprehensive error handling
- Adherence to clean architecture principles

## Outcome

- ✅ Impact: Created comprehensive technical plan for todo CLI application with clean architecture
- 🧪 Tests: Referenced contracts and validation strategies for comprehensive testing
- 📁 Files: Created plan.md, data-model.md, contracts, and quickstart guide
- 🔁 Next prompts: Ready for task breakdown phase with /sp.tasks
- 🧠 Reflection: Plan aligns with constitution and AGENTS.md requirements

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All planning requirements met
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to task breakdown phase