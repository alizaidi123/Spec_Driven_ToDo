# Todo CLI Data Model

## Task Entity

### Definition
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

### Fields
- **id**: Unique integer identifier, auto-incremented starting from 1
  - Type: int
  - Constraints: Must be positive, unique across all tasks
  - Generated: Auto-assigned by storage layer

- **title**: Required string representing the task name or brief description
  - Type: str
  - Constraints: Cannot be empty or None
  - Validation: Must be non-empty string

- **description**: Optional string with additional details about the task
  - Type: Optional[str]
  - Constraints: Can be None or non-empty string
  - Default: None

- **completed**: Boolean indicating whether the task is completed
  - Type: bool
  - Constraints: Must be boolean value
  - Default: False

- **created_at**: Timestamp of when the task was added
  - Type: datetime
  - Constraints: Must be valid datetime object
  - Default: Current timestamp at creation

### Validation Rules
1. **ID Validation**: Must be a positive integer, unique across all tasks
2. **Title Validation**: Must be a non-empty string (length > 0)
3. **Description Validation**: Can be None or non-empty string
4. **Completion Validation**: Must be a boolean value (True/False)

### Helper Methods
- `is_completed()`: Returns True if task is completed, False otherwise
- `mark_completed()`: Sets completed status to True
- `mark_pending()`: Sets completed status to False
- `__str__()`: Returns formatted string representation for display

### State Transitions
- **Created**: New task with completed=False
- **Completed**: Task status changes from False to True (completed=True)
- **Pending**: Task status changes from True to False (completed=False) [if feature needed]

## Storage Model

### In-Memory Storage Structure
```python
# Internal storage structure
storage: Dict[int, Task] = {}
next_id: int = 1
```

### Storage Operations
- **Add Task**: Insert new task with auto-generated ID
- **Get Task**: Retrieve task by ID
- **Update Task**: Modify existing task by ID
- **Delete Task**: Remove task by ID
- **List Tasks**: Return all tasks or filtered subset
- **Find Tasks**: Return tasks matching specific criteria (completed/pending)

### ID Management
- Auto-increment starting from 1
- Maintain next available ID counter
- Handle ID reuse scenarios (if delete implementation allows ID gaps)
- Ensure ID uniqueness across all operations