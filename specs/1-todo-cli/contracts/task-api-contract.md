# Task API Contract

This document defines the contract for task operations in the Todo CLI application. These represent the internal service layer interfaces that will be implemented in the Python application.

## Service Interface: TaskService

### Add Task Operation
```
Method: add_task(title: str, description: Optional[str] = None) -> Task
```

**Input Parameters:**
- `title` (required): String representing the task title
- `description` (optional): String with additional task details

**Preconditions:**
- Title must be a non-empty string
- Description can be None or non-empty string

**Postconditions:**
- New Task object is created with auto-incremented ID
- Task is stored in memory
- Task completion status is set to False by default

**Return Value:**
- Task object with assigned ID and all properties set

**Error Conditions:**
- If title is empty or None: raises ValueError with message "Title cannot be empty"

---

### Get Task Operation
```
Method: get_task(task_id: int) -> Optional[Task]
```

**Input Parameters:**
- `task_id` (required): Integer representing the unique task identifier

**Preconditions:**
- task_id must be a positive integer

**Postconditions:**
- None

**Return Value:**
- Task object if found
- None if task does not exist

**Error Conditions:**
- If task_id is not positive: raises ValueError
- If task with given ID doesn't exist: returns None

---

### List Tasks Operation
```
Method: list_tasks(filter_completed: Optional[str] = None) -> List[Task]
```

**Input Parameters:**
- `filter_completed` (optional): String indicating filter type
  - "completed": Return only completed tasks
  - "pending": Return only pending tasks
  - None: Return all tasks

**Preconditions:**
- filter_completed must be one of: None, "completed", "pending"

**Postconditions:**
- None

**Return Value:**
- List of Task objects matching the filter criteria
- Empty list if no tasks match criteria

**Error Conditions:**
- If filter_completed is not in allowed values: raises ValueError

---

### Update Task Operation
```
Method: update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]
```

**Input Parameters:**
- `task_id` (required): Integer representing the unique task identifier
- `title` (optional): New title for the task
- `description` (optional): New description for the task

**Preconditions:**
- task_id must be a positive integer
- At least one of title or description must be provided
- If provided, title must be non-empty string

**Postconditions:**
- Task with given ID is updated with provided fields
- Other fields remain unchanged

**Return Value:**
- Updated Task object if successful
- None if task with given ID doesn't exist

**Error Conditions:**
- If task_id is not positive: raises ValueError
- If title is provided but empty: raises ValueError
- If neither title nor description is provided: raises ValueError
- If task with given ID doesn't exist: returns None

---

### Delete Task Operation
```
Method: delete_task(task_id: int) -> bool
```

**Input Parameters:**
- `task_id` (required): Integer representing the unique task identifier

**Preconditions:**
- task_id must be a positive integer

**Postconditions:**
- Task with given ID is removed from storage (if it existed)

**Return Value:**
- True if task was successfully deleted
- False if task with given ID didn't exist

**Error Conditions:**
- If task_id is not positive: raises ValueError

---

### Mark Task Complete Operation
```
Method: mark_task_complete(task_id: int, completed: bool = True) -> Optional[Task]
```

**Input Parameters:**
- `task_id` (required): Integer representing the unique task identifier
- `completed` (optional): Boolean indicating completion status (default True)

**Preconditions:**
- task_id must be a positive integer

**Postconditions:**
- Task with given ID has completion status updated to specified value

**Return Value:**
- Updated Task object if successful
- None if task with given ID doesn't exist

**Error Conditions:**
- If task_id is not positive: raises ValueError
- If task with given ID doesn't exist: returns None