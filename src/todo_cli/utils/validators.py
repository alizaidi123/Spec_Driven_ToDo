"""
Input validation and utility functions for the Todo CLI application.
Provides reusable validation and formatting functions for various operations.
"""
from typing import Union, List
from todo_cli.models.task import Task


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty.

    Args:
        title: The title string to validate

    Returns:
        True if title is valid, False otherwise
    """
    return bool(title and title.strip())


def validate_task_id(task_id: Union[str, int]) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id: The task ID to validate (as string or int)

    Returns:
        True if task ID is valid, False otherwise
    """
    try:
        id_as_int = int(task_id)
        return id_as_int > 0
    except (ValueError, TypeError):
        return False


def validate_menu_option(option: Union[str, int], valid_options: list) -> bool:
    """
    Validate that a menu option is one of the valid options.

    Args:
        option: The menu option to validate (as string or int)
        valid_options: List of valid options

    Returns:
        True if option is valid, False otherwise
    """
    try:
        option_as_int = int(option)
        return option_as_int in valid_options
    except (ValueError, TypeError):
        return False


def validate_boolean_string(value: str) -> bool:
    """
    Validate that a string represents a boolean value.

    Args:
        value: The string to validate

    Returns:
        True if string represents a boolean value, False otherwise
    """
    return value.lower() in ['true', 'false', 'yes', 'no', '1', '0']


def clean_input(user_input: str) -> str:
    """
    Clean user input by stripping whitespace.

    Args:
        user_input: The raw user input string

    Returns:
        Cleaned string with leading/trailing whitespace removed
    """
    return user_input.strip() if user_input else ""


def format_confirmation_prompt(message: str) -> str:
    """
    Format a confirmation prompt with standard structure.

    Args:
        message: The confirmation message

    Returns:
        Formatted confirmation prompt string
    """
    return f"{message} (y/n): "


def format_task_display(task: Task) -> str:
    """
    Format a task for display in the CLI.

    Args:
        task: The Task object to format

    Returns:
        Formatted string representation of the task
    """
    status = "✓" if task.completed else "○"
    desc = f"\n   Description: {task.description}" if task.description else ""
    return f"[{status}] {task.id}. {task.title}{desc}"


def format_tasks_list(tasks: List[Task], title: str = "Tasks") -> str:
    """
    Format a list of tasks for display in the CLI.

    Args:
        tasks: List of Task objects to format
        title: Title to display above the task list

    Returns:
        Formatted string with all tasks
    """
    if not tasks:
        return f"\n{title}: No tasks found."

    formatted_tasks = [format_task_display(task) for task in tasks]
    return f"\n{title}:\n" + "\n".join(formatted_tasks)


def format_task_count(tasks: List[Task]) -> str:
    """
    Format a count summary of tasks.

    Args:
        tasks: List of Task objects to count

    Returns:
        Formatted string with task count information
    """
    total = len(tasks)
    completed = sum(1 for task in tasks if task.completed)
    pending = total - completed
    return f"Total: {total}, Completed: {completed}, Pending: {pending}"