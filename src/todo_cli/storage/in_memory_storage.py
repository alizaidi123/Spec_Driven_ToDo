"""
In-memory storage implementation for the Todo CLI application.
Provides CRUD operations for tasks using dictionary-based storage.
"""
from typing import Dict, List, Optional
from todo_cli.models.task import Task


class InMemoryStorage:
    """
    In-memory storage for tasks using a dictionary with ID as key.

    Attributes:
        _storage: Dictionary mapping task ID to Task objects
        _next_id: Integer counter for auto-incrementing task IDs
    """

    def __init__(self) -> None:
        """Initialize the in-memory storage with empty dictionary and ID counter."""
        self._storage: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, task: Task) -> Task:
        """
        Add a new task to storage with auto-incremented ID.

        Args:
            task: Task object to add (ID will be assigned automatically)

        Returns:
            Task object with assigned ID
        """
        task.id = self._next_id
        self._storage[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: Integer ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        return self._storage.get(task_id)

    def update_task(self, task_id: int, updated_task: Task) -> Optional[Task]:
        """
        Update an existing task in storage.

        Args:
            task_id: Integer ID of the task to update
            updated_task: Task object with updated information

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        if task_id not in self._storage:
            return None

        # Preserve the original ID
        updated_task.id = task_id
        self._storage[task_id] = updated_task
        return updated_task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from storage.

        Args:
            task_id: Integer ID of the task to delete

        Returns:
            True if task was deleted, False if task didn't exist
        """
        if task_id in self._storage:
            del self._storage[task_id]
            return True
        return False

    def list_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from storage.

        Returns:
            List of all Task objects
        """
        return list(self._storage.values())

    def list_completed_tasks(self) -> List[Task]:
        """
        Retrieve all completed tasks from storage.

        Returns:
            List of completed Task objects
        """
        return [task for task in self._storage.values() if task.completed]

    def list_pending_tasks(self) -> List[Task]:
        """
        Retrieve all pending tasks from storage.

        Returns:
            List of pending Task objects
        """
        return [task for task in self._storage.values() if not task.completed]