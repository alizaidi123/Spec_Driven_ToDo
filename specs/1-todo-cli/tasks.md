# Todo CLI Implementation Tasks

## Feature Overview
In-Memory Python Todo CLI Application with 5 core features: Add Task, View Tasks, Update Task, Delete Task, Mark Task Complete

## Implementation Strategy
- MVP approach: Implement core functionality first, then add advanced features
- Each user story is independently testable
- Tasks organized in dependency order
- Verification at each phase

## Dependencies
- User Story 2 (View Tasks) requires foundational Task model and storage
- Other user stories depend on the foundational components

## Parallel Execution Opportunities
- Task model and CLI interface components can be developed in parallel after foundational setup
- Individual service methods can be implemented in parallel once the base service exists

---

## Phase 1: Project Setup

### Goal
Initialize Python project with proper structure and dependencies

### Independent Test Criteria
- Project directory structure matches plan
- pyproject.toml is configured correctly
- Basic run command works without errors

### Tasks
- [X] T001 Create src directory structure per implementation plan
- [X] T002 Create pyproject.toml with Python 3.13+ requirement and uv configuration
- [X] T003 Create basic __init__.py files in all directories
- [X] T004 [P] Create README.md with project overview and setup instructions
- [X] T005 [P] Create CLAUDE.md with Claude Code rules for this project

---

## Phase 2: Foundational Components

### Goal
Implement core data model and in-memory storage for the application

### Independent Test Criteria
- Task model can be instantiated with required fields
- Storage can add, retrieve, update, and delete tasks
- Auto-increment ID functionality works correctly

### Tasks
- [X] T006 Create Task data model in src/models/task.py following data-model.md specification
- [X] T007 Create in-memory storage interface in src/storage/in_memory_storage.py
- [X] T008 Implement add_task functionality with auto-increment ID in storage
- [X] T009 Implement get_task functionality in storage
- [X] T010 Implement update_task functionality in storage
- [X] T011 Implement delete_task functionality in storage
- [X] T012 Implement list_tasks functionality in storage
- [X] T013 Implement filtered list functionality (completed/pending) in storage

---

## Phase 3: [US1] Add Task Feature

### Goal
Implement the ability to add new tasks with title and optional description

### User Story
User enters title and optional description, system assigns unique ID and stores task in memory

### Independent Test Criteria
- User can add a task with just a title
- User can add a task with both title and description
- System assigns unique, auto-incremented ID to each task
- Added task is stored in memory and retrievable

### Tasks
- [X] T014 Create TaskService class in src/services/task_service.py
- [X] T015 Implement add_task method in TaskService with validation
- [X] T016 Create input validation utilities in src/utils/validators.py
- [X] T017 Implement title validation to ensure it's not empty
- [X] T018 [P] Create CLI function for adding tasks in src/main.py
- [X] T019 [P] Add menu option 1 (Add Task) to the main menu in src/main.py
- [X] T020 Test the add task functionality end-to-end

---

## Phase 4: [US2] View Tasks Feature

### Goal
Implement the ability to view tasks in different modes (all, completed, pending)

### User Story
User selects view mode (all, completed, pending) and sees formatted list of tasks with IDs and status

### Independent Test Criteria
- User can view all tasks
- User can view only completed tasks
- User can view only pending tasks
- Tasks are displayed with ID, title, description, and completion status

### Tasks
- [X] T021 Implement list_tasks method in TaskService with filtering options
- [X] T022 Create task display formatting utilities in src/utils/validators.py
- [X] T023 [P] Create CLI function for viewing tasks in src/main.py
- [X] T024 [P] Add submenu for view options (all/completed/pending) in src/main.py
- [X] T025 [P] Add menu option 2 (View Tasks) to the main menu in src/main.py
- [X] T026 Test the view tasks functionality end-to-end

---

## Phase 5: [US3] Update Task Feature

### Goal
Implement the ability to update existing tasks by ID

### User Story
User provides valid task ID and new title/description, system validates existence and updates the task

### Independent Test Criteria
- System validates that the provided ID exists before attempting update
- User can update just the title of a task
- User can update just the description of a task
- User can update both title and description of a task
- Original ID is preserved during update operation

### Tasks
- [ ] T027 Implement update_task method in TaskService with ID validation
- [ ] T028 [P] Create CLI function for updating tasks in src/main.py
- [ ] T029 [P] Add menu option 3 (Update Task) to the main menu in src/main.py
- [ ] T030 Implement validation for task existence before update
- [ ] T031 Test the update task functionality end-to-end

---

## Phase 6: [US4] Delete Task Feature

### Goal
Implement the ability to delete tasks by ID with confirmation

### User Story
User provides valid task ID, system confirms deletion and removes task from memory

### Independent Test Criteria
- System validates that the provided ID exists before attempting deletion
- User is prompted for confirmation before deletion (y/n)
- Task is removed from memory upon confirmation
- Cancellation is handled if user declines confirmation

### Tasks
- [ ] T032 Implement delete_task method in TaskService with ID validation
- [ ] T033 Create confirmation prompt utilities in src/utils/validators.py
- [ ] T034 [P] Create CLI function for deleting tasks in src/main.py
- [ ] T035 [P] Add menu option 4 (Delete Task) to the main menu in src/main.py
- [ ] T036 Implement confirmation prompt for deletion
- [ ] T037 Test the delete task functionality end-to-end

---

## Phase 7: [US5] Mark Task Complete Feature

### Goal
Implement the ability to mark tasks as complete by ID

### User Story
User provides valid task ID, system validates existence and updates completion status

### Independent Test Criteria
- System validates that the provided ID exists before updating status
- Task completion status is updated to completed (True)
- All other task data is preserved during status update
- System can mark tasks as incomplete as well (if needed)

### Tasks
- [ ] T038 Implement mark_task_complete method in TaskService with ID validation
- [ ] T039 [P] Create CLI function for marking tasks complete in src/main.py
- [ ] T040 [P] Add menu option 5 (Mark Complete) to the main menu in src/main.py
- [ ] T041 Test the mark complete functionality end-to-end

---

## Phase 8: [US6] CLI Interface and Error Handling

### Goal
Implement the complete interactive menu system and error handling

### User Story
System provides an interactive menu loop with numbered options and handles invalid inputs gracefully

### Independent Test Criteria
- Menu displays all required options (1-5 and 0 to exit)
- Invalid menu selections are handled gracefully
- Invalid inputs (non-numeric, out-of-range) are handled without crashing
- Application returns to main menu after each operation unless exiting
- All error messages are clear and actionable

### Tasks
- [ ] T042 Implement main menu loop in src/main.py with all required options
- [ ] T043 Add menu option 0 (Exit) to the main menu in src/main.py
- [ ] T044 Implement input validation for menu selections
- [ ] T045 Implement graceful error handling for invalid inputs
- [ ] T046 Add error messages that are clear and actionable
- [ ] T047 Ensure application returns to main menu after operations
- [ ] T048 Test complete menu flow and error handling

---

## Phase 9: Polish & Cross-Cutting Concerns

### Goal
Finalize the application with proper documentation, type hints, and verification

### Independent Test Criteria
- All functions have proper type hints
- Code follows clean architecture principles
- All 5 features work correctly as specified
- Application is stable and doesn't crash with invalid inputs
- README.md is updated with complete usage instructions

### Tasks
- [ ] T049 Add type hints to all functions and methods
- [ ] T050 Update README.md with complete usage instructions
- [ ] T051 [P] Update CLAUDE.md with project-specific information
- [ ] T052 Add docstrings to all classes and functions
- [ ] T053 Perform final integration testing of all features
- [ ] T054 Verify all acceptance criteria from spec.md are met
- [ ] T055 Run complete end-to-end verification of all features

---

## MVP Scope
The MVP includes:
- T001-T013: Project setup and foundational components
- T014-T020: Add Task feature
- T021-T026: View Tasks feature
- T042, T043, T044: Basic menu system
- This provides core functionality for adding and viewing tasks with a working menu system