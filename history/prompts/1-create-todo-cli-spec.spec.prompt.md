---
id: 1
title: create-todo-cli-spec
stage: spec
date: 2025-12-28
surface: agent
model: Claude Sonnet 4.5
feature: 1-todo-cli
branch: 1-todo-cli
user: user
command: /sp.specify
labels: [specification, todo, cli]
links:
  spec: specs/1-todo-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-todo-cli/spec.md
 - specs/1-todo-cli/checklists/requirements.md
tests:
 - specs/1-todo-cli/checklists/requirements.md
---

## Prompt

Project: In-Memory Python Todo CLI Application

Objective:
Build a command-line todo application that stores tasks in memory only.

Functional Requirements:
1. Add Task
   - Required: title
   - Optional: description
   - Auto-increment integer ID starting from 1

2. View Tasks
   - View all tasks
   - View completed tasks
   - View pending tasks

3. Update Task
   - Update title and/or description by task ID
   - Validate ID existence

4. Delete Task
   - Delete task by ID
   - Require confirmation (y/n)

5. Mark Task Complete
   - Mark task as completed by ID

CLI Requirements:
- Interactive menu loop:
  1 Add Task
  2 View Tasks
  3 Update Task
  4 Delete Task
  5 Mark Complete
  0 Exit
- Graceful handling of invalid inputs
- No crashes

Non-Functional Requirements:
- Python 3.13+
- uv
- In-memory only
- Clean code
- Type hints
- Simple and readable structure

Deliverables:
- /src Python code
- README.md
- CLAUDE.md
- specs/history containing spec lifecycle

Acceptance Criteria:
- All 5 features work correctly

## Response snapshot

# Todo CLI Feature Specification

## Overview
A command-line todo application that stores tasks in memory only, providing basic task management functionality through an interactive menu system.

## User Scenarios & Testing

### Primary User Scenarios
1. **Adding a new task**: User enters title and optional description, system assigns unique ID and stores task in memory
2. **Viewing tasks**: User selects view mode (all, completed, pending) and sees formatted list of tasks with IDs and status
3. **Updating a task**: User provides valid task ID and new title/description, system validates existence and updates the task
4. **Deleting a task**: User provides valid task ID, system confirms deletion and removes task from memory
5. **Marking task complete**: User provides valid task ID, system validates existence and updates completion status

### Testing Scenarios
- User can successfully add tasks with title and optional description
- User can view all tasks, completed tasks, and pending tasks separately
- User can update existing tasks by ID
- User can delete tasks with confirmation prompt
- User can mark tasks as complete by ID
- System handles invalid inputs gracefully without crashing
- System validates ID existence before update/delete/complete operations

## Functional Requirements

### 1. Add Task
- System must accept a required title parameter when adding a task
- System must accept an optional description parameter when adding a task
- System must auto-assign an integer ID starting from 1, incrementing for each new task
- System must store the task in memory with its assigned ID
- System must maintain task data including ID, title, description, and completion status

### 2. View Tasks
- System must provide option to view all tasks
- System must provide option to view only completed tasks
- System must provide option to view only pending tasks
- System must display tasks with their ID, title, description, and completion status
- System must format output in a readable manner for command-line interface

### 3. Update Task
- System must accept a task ID and allow updating title and/or description
- System must validate that the provided ID exists before attempting update
- System must preserve the original ID during the update operation
- System must update only the fields provided (partial updates allowed)

### 4. Delete Task
- System must accept a task ID for deletion
- System must validate that the provided ID exists before attempting deletion
- System must prompt user for confirmation before deleting (y/n)
- System must remove the task from memory upon confirmation
- System must handle cancellation if user declines confirmation

### 5. Mark Task Complete
- System must accept a task ID to mark as complete
- System must validate that the provided ID exists before updating status
- System must update the task's completion status to completed
- System must preserve all other task data during status update

### 6. CLI Interface Requirements
- System must provide an interactive menu loop with numbered options:
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Mark Complete
  0. Exit
- System must handle invalid menu selections gracefully
- System must handle invalid inputs (non-numeric, out-of-range) without crashing
- System must return to main menu after each operation unless exiting

## Success Criteria

### Functional Success Metrics
- 100% of task operations (add, view, update, delete, complete) complete successfully when provided with valid inputs
- 100% of invalid inputs are handled gracefully without application crashes
- 95% of user interactions result in expected outcomes (correct task operations)

### User Experience Metrics
- Users can complete any task operation within 3 interactions or less
- Users can successfully navigate the menu system without confusion
- Error messages are clear and actionable for users to correct their input

### Performance Metrics
- Menu navigation responds to user input within 1 second
- Task operations complete within 1 second each
- Application maintains responsive performance with up to 1000 tasks in memory

## Key Entities

### Task
- **ID**: Unique integer identifier, auto-incremented starting from 1
- **Title**: Required string representing the task name or brief description
- **Description**: Optional string with additional details about the task
- **Completion Status**: Boolean indicating whether the task is completed (true) or pending (false)
- **Created Time**: Timestamp of when the task was added (implied, not directly manipulated by user)

## Assumptions
- The application runs in a terminal/command-line environment
- Users are familiar with basic command-line interaction
- The application stores all data in memory only and does not persist data between sessions
- Users will provide reasonable input lengths for titles and descriptions
- The application will run on systems with sufficient memory to store user tasks
- Users understand that tasks will be lost when the application exits

## Dependencies
- Python 3.13+ runtime environment
- Standard Python libraries for command-line interaction
- Terminal/Console interface for user interaction

## Scope
### In Scope
- All 5 core task management features (add, view, update, delete, mark complete)
- Interactive menu system with numbered options
- Input validation and error handling
- In-memory data storage
- Command-line user interface

### Out of Scope
- Data persistence between application sessions
- Network connectivity or remote storage
- Web interface or GUI
- Multi-user functionality
- Task categorization or tagging beyond completion status
- Task scheduling or due dates
- Import/export functionality

## Outcome

- ✅ Impact: Created comprehensive specification for todo CLI application with all 5 required features
- 🧪 Tests: Created requirements checklist to validate specification quality
- 📁 Files: Created spec.md and requirements checklist in specs/1-todo-cli directory
- 🔁 Next prompts: Ready for planning phase with /sp.plan
- 🧠 Reflection: Specification is complete and ready for implementation planning

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All specification requirements met
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to planning phase