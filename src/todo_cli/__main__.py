"""
Main entry point for the Todo CLI application.
Implements the interactive menu system and user interaction logic.
"""
from typing import Optional
from todo_cli.models.task import Task
from todo_cli.services.task_service import TaskService
from todo_cli.storage.in_memory_storage import InMemoryStorage
from todo_cli.utils.validators import (
    validate_task_title,
    clean_input,
    validate_menu_option,
    format_tasks_list,
    format_task_count
)


def add_task_cli(task_service: TaskService) -> None:
    """
    CLI function for adding a new task.

    Args:
        task_service: TaskService instance to use for task operations
    """
    print("\n--- Add New Task ---")

    # Get title from user
    title = input("Enter task title: ").strip()

    # Validate title
    if not validate_task_title(title):
        print("Error: Task title cannot be empty.")
        return

    # Get optional description
    description = input("Enter task description (optional, press Enter to skip): ")
    description = clean_input(description)
    if not description:
        description = None

    try:
        # Add the task
        task = task_service.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error adding task: {e}")


def view_tasks_cli(task_service: TaskService) -> None:
    """
    CLI function for viewing tasks with filtering options.

    Args:
        task_service: TaskService instance to use for task operations
    """
    print("\n--- View Tasks ---")
    print("1. View All Tasks")
    print("2. View Completed Tasks")
    print("3. View Pending Tasks")
    print("4. Back to Main Menu")

    try:
        choice = input("Select an option (1-4): ").strip()

        # Validate menu option
        if not validate_menu_option(choice, [1, 2, 3, 4]):
            print("Invalid option. Please select a number between 1 and 4.")
            return

        option = int(choice)

        if option == 1:
            tasks = task_service.list_tasks()
            print(format_tasks_list(tasks, "All Tasks"))
            print(format_task_count(tasks))
        elif option == 2:
            tasks = task_service.list_tasks('completed')
            print(format_tasks_list(tasks, "Completed Tasks"))
            print(format_task_count(tasks))
        elif option == 3:
            tasks = task_service.list_tasks('pending')
            print(format_tasks_list(tasks, "Pending Tasks"))
            print(format_task_count(tasks))
        # Option 4 is just to return to main menu
    except ValueError:
        print("Invalid input. Please enter a number.")


def display_menu() -> None:
    """Display the main menu options to the user."""
    print("\n--- Todo CLI Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("0. Exit")
    print("----------------------")


def test_view_tasks_end_to_end() -> bool:
    """
    Test the view tasks functionality end-to-end from CLI to display.

    Returns:
        True if all tests pass, False otherwise
    """
    print("\n--- Testing View Tasks End-to-End ---")

    # Initialize a fresh storage and service for testing
    storage = InMemoryStorage()
    task_service = TaskService(storage)

    # Add some test tasks
    task1 = task_service.add_task("Test Task 1", "Description for task 1")
    task2 = task_service.add_task("Test Task 2", "Description for task 2")
    task3 = task_service.add_task("Test Task 3")

    # Mark one task as completed
    task_service.mark_task_complete(2)  # Task 2 is now completed

    # Test 1: List all tasks
    try:
        all_tasks = task_service.list_tasks()
        if len(all_tasks) != 3:
            print("FAIL: Test 1 - Should have 3 tasks when listing all")
            return False
        print("PASS: Test 1 - List all tasks")
    except Exception as e:
        print(f"FAIL: Test 1 - List all tasks - {e}")
        return False

    # Test 2: List completed tasks only
    try:
        completed_tasks = task_service.list_tasks('completed')
        if len(completed_tasks) != 1:
            print("FAIL: Test 2 - Should have 1 completed task")
            return False
        if completed_tasks[0].id != 2:
            print(f"FAIL: Test 2 - Expected task 2 to be completed, got {completed_tasks[0].id}")
            return False
        print("PASS: Test 2 - List completed tasks only")
    except Exception as e:
        print(f"FAIL: Test 2 - List completed tasks only - {e}")
        return False

    # Test 3: List pending tasks only
    try:
        pending_tasks = task_service.list_tasks('pending')
        if len(pending_tasks) != 2:
            print("FAIL: Test 3 - Should have 2 pending tasks")
            return False
        pending_ids = {task.id for task in pending_tasks}
        if pending_ids != {1, 3}:
            print(f"FAIL: Test 3 - Expected pending tasks to be {{1, 3}}, got {pending_ids}")
            return False
        print("PASS: Test 3 - List pending tasks only")
    except Exception as e:
        print(f"FAIL: Test 3 - List pending tasks only - {e}")
        return False

    # Test 4: Verify formatting utilities work with the tasks
    try:
        from todo_cli.utils.validators import format_tasks_list, format_task_count

        formatted_list = format_tasks_list(all_tasks, "Test Tasks")
        if "Test Task 1" not in formatted_list or "Test Task 2" not in formatted_list:
            print("FAIL: Test 4 - Formatting should include all task titles")
            return False

        count_summary = format_task_count(all_tasks)
        if "Total: 3" not in count_summary:
            print("FAIL: Test 4 - Count summary should show total of 3")
            return False

        print("PASS: Test 4 - Formatting utilities work correctly")
    except Exception as e:
        print(f"FAIL: Test 4 - Formatting utilities work correctly - {e}")
        return False

    # Test 5: Verify task status is correctly reflected
    try:
        all_tasks = task_service.list_tasks()
        completed_task = next((t for t in all_tasks if t.id == 2), None)
        pending_task = next((t for t in all_tasks if t.id == 1), None)

        if not completed_task or not completed_task.completed:
            print("FAIL: Test 5 - Task 2 should be marked as completed")
            return False
        if not pending_task or pending_task.completed:
            print("FAIL: Test 5 - Task 1 should be marked as pending")
            return False
        print("PASS: Test 5 - Task status correctly reflected")
    except Exception as e:
        print(f"FAIL: Test 5 - Task status correctly reflected - {e}")
        return False

    print("\nAll view tasks end-to-end tests passed!")
    return True


def test_add_task_end_to_end() -> bool:
    """
    Test the add task functionality end-to-end from CLI to storage.

    Returns:
        True if all tests pass, False otherwise
    """
    print("\n--- Testing Add Task End-to-End ---")

    # Initialize a fresh storage and service for testing
    storage = InMemoryStorage()
    task_service = TaskService(storage)

    # Test 1: Add a task with title only
    try:
        task1 = task_service.add_task("Test Task 1")
        if task1.id != 1 or task1.title != "Test Task 1":
            print("FAIL: Test 1 - Add task with title only")
            return False
        print("PASS: Test 1 - Add task with title only")
    except Exception as e:
        print(f"FAIL: Test 1 - Add task with title only - {e}")
        return False

    # Test 2: Add a task with title and description
    try:
        task2 = task_service.add_task("Test Task 2", "This is a test description")
        if task2.id != 2 or task2.title != "Test Task 2" or task2.description != "This is a test description":
            print("FAIL: Test 2 - Add task with title and description")
            return False
        print("PASS: Test 2 - Add task with title and description")
    except Exception as e:
        print(f"FAIL: Test 2 - Add task with title and description - {e}")
        return False

    # Test 3: Verify tasks are stored correctly
    try:
        retrieved_task1 = storage.get_task(1)
        retrieved_task2 = storage.get_task(2)

        if not retrieved_task1 or retrieved_task1.title != "Test Task 1":
            print("FAIL: Test 3 - Verify task 1 stored correctly")
            return False
        if not retrieved_task2 or retrieved_task2.title != "Test Task 2":
            print("FAIL: Test 3 - Verify task 2 stored correctly")
            return False
        print("PASS: Test 3 - Verify tasks stored correctly")
    except Exception as e:
        print(f"FAIL: Test 3 - Verify tasks stored correctly - {e}")
        return False

    # Test 4: Verify auto-increment ID functionality
    try:
        all_tasks = storage.list_tasks()
        if len(all_tasks) != 2:
            print("FAIL: Test 4 - Verify correct number of tasks stored")
            return False

        # Check that IDs are 1 and 2
        task_ids = {task.id for task in all_tasks}
        if task_ids != {1, 2}:
            print(f"FAIL: Test 4 - Expected IDs {{1, 2}}, got {task_ids}")
            return False
        print("PASS: Test 4 - Verify auto-increment ID functionality")
    except Exception as e:
        print(f"FAIL: Test 4 - Verify auto-increment ID functionality - {e}")
        return False

    # Test 5: Verify validation (try to add task with empty title)
    try:
        task_service.add_task("")
        print("FAIL: Test 5 - Validation should prevent empty title")
        return False
    except ValueError:
        print("PASS: Test 5 - Validation correctly prevents empty title")
    except Exception as e:
        print(f"FAIL: Test 5 - Unexpected error during validation test - {e}")
        return False

    print("\nAll add task end-to-end tests passed!")
    return True


def main() -> None:
    """
    Main function to run the Todo CLI application.
    Initializes services and starts the interactive menu.
    """
    # Check if we're running tests
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "test":
            success = test_add_task_end_to_end()
            exit(0 if success else 1)
        elif sys.argv[1] == "test-view":
            success = test_view_tasks_end_to_end()
            exit(0 if success else 1)

    # Initialize storage and service
    storage = InMemoryStorage()
    task_service = TaskService(storage)

    print("Welcome to the Todo CLI Application!")
    print("Manage your tasks efficiently with this simple tool.")

    while True:
        display_menu()
        try:
            choice = input("Select an option (0-5): ").strip()

            # Validate menu option
            if not validate_menu_option(choice, [0, 1, 2, 3, 4, 5]):
                print("Invalid option. Please select a number between 0 and 5.")
                continue

            option = int(choice)

            if option == 1:
                add_task_cli(task_service)
            elif option == 2:
                view_tasks_cli(task_service)
            elif option == 0:
                print("Thank you for using Todo CLI. Goodbye!")
                break
            else:
                print("Feature not yet implemented.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nThank you for using Todo CLI. Goodbye!")
            break


if __name__ == "__main__":
    main()