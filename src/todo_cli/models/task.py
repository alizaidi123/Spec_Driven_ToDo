"""
Task data model for the Todo CLI application.
Defines the structure of a task with ID, title, description, and completion status.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo task with ID, title, description, and completion status.

    Attributes:
        id: Unique integer identifier (auto-incremented)
        title: Required string (task name/description)
        description: Optional string (additional task details)
        completed: Boolean (completion status, defaults to False)
        created_at: DateTime (timestamp of creation)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: Optional[datetime] = None

    def __post_init__(self):
        """Set the creation timestamp if not already set."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def mark_completed(self) -> None:
        """Mark the task as completed."""
        self.completed = True

    def mark_pending(self) -> None:
        """Mark the task as pending (not completed)."""
        self.completed = False

    def __str__(self) -> str:
        """
        Return a formatted string representation of the task for display.

        Returns:
            Formatted string with ID, title, description, and completion status
        """
        status = "✓" if self.completed else "○"
        desc = f" - {self.description}" if self.description else ""
        return f"[{status}] {self.id}. {self.title}{desc}"