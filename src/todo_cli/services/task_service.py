"""
Task service layer for the Todo CLI application.
Implements business logic for all task operations.
"""
from typing import List, Optional
from todo_cli.models.task import Task
from todo_cli.storage.in_memory_storage import InMemoryStorage


class TaskService:
    """
    Service layer for task operations implementing business logic.

    This class coordinates between the task model and storage layer,
    providing a clean interface for all task-related operations.
    """

    def __init__(self, storage: InMemoryStorage) -> None:
        """
        Initialize the TaskService with a storage instance.

        Args:
            storage: InMemoryStorage instance to use for data operations
        """
        self.storage = storage

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the provided title and optional description.

        Args:
            title: Required title for the new task
            description: Optional description for the new task

        Returns:
            The newly created Task object with assigned ID

        Raises:
            ValueError: If title is empty or None
        """
        # Validate that title is not empty
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Create a new task instance
        task = Task(id=0, title=title, description=description)  # ID will be assigned by storage
        # Add the task to storage (which assigns the ID)
        return self.storage.add_task(task)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: Integer ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        return self.storage.get_task(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task with new title and/or description.

        Args:
            task_id: Integer ID of the task to update
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        # Get the existing task
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return None

        # Update fields if provided
        if title is not None:
            existing_task.title = title
        if description is not None:
            existing_task.description = description

        # Update the task in storage
        return self.storage.update_task(task_id, existing_task)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: Integer ID of the task to delete

        Returns:
            True if task was deleted, False if task didn't exist
        """
        return self.storage.delete_task(task_id)

    def list_tasks(self, filter_completed: Optional[str] = None) -> List[Task]:
        """
        Retrieve all tasks or filtered subset based on completion status.

        Args:
            filter_completed: Optional filter - 'completed', 'pending', or None for all

        Returns:
            List of Task objects matching the filter criteria
        """
        if filter_completed == 'completed':
            return self.storage.list_completed_tasks()
        elif filter_completed == 'pending':
            return self.storage.list_pending_tasks()
        else:
            return self.storage.list_tasks()

    def mark_task_complete(self, task_id: int, completed: bool = True) -> Optional[Task]:
        """
        Update the completion status of a task.

        Args:
            task_id: Integer ID of the task to update
            completed: Boolean status to set (default True)

        Returns:
            Updated Task object if successful, None if task doesn't exist
        """
        # Get the existing task
        existing_task = self.storage.get_task(task_id)
        if existing_task is None:
            return None

        # Update completion status
        existing_task.completed = completed

        # Update the task in storage
        return self.storage.update_task(task_id, existing_task)