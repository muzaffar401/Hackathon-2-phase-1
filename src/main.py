"""
Todo Console App - Phase I
A simple command-line todo application with 5 features:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete
"""

from datetime import datetime
from typing import Dict, List, Optional


# Global tasks storage (in-memory)
tasks: List[Dict[str, any]] = []


def get_next_id() -> int:
    """
    Generate the next task ID.
    
    Returns:
        int: The next available ID (1 if no tasks exist, else max_id + 1)
    """
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def get_current_timestamp() -> str:
    """
    Get current timestamp in ISO 8601 format.
    
    Returns:
        str: Current timestamp in format "YYYY-MM-DDTHH:MM:SS"
    """
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def format_timestamp(iso_timestamp: str) -> str:
    """
    Convert ISO timestamp to readable format.
    
    Args:
        iso_timestamp: ISO format timestamp "YYYY-MM-DDTHH:MM:SS"
    
    Returns:
        str: Readable format "YYYY-MM-DD HH:MM"
    """
    try:
        dt = datetime.strptime(iso_timestamp, "%Y-%m-%dT%H:%M:%S")
        return dt.strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return iso_timestamp


def validate_title(title: str) -> tuple[bool, Optional[str]]:
    """
    Validate task title.
    
    Args:
        title: Title to validate
    
    Returns:
        tuple: (is_valid, error_message)
    """
    title = title.strip()
    if not title:
        return False, "Error: Title cannot be empty"
    if len(title) > 200:
        return False, "Error: Title too long (max 200 characters)"
    return True, None


def validate_description(description: str) -> tuple[bool, Optional[str]]:
    """
    Validate task description.
    
    Args:
        description: Description to validate
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if len(description) > 1000:
        return False, "Error: Description too long (max 1000 characters)"
    return True, None


def find_task_by_id(task_id: int) -> Optional[Dict[str, any]]:
    """
    Find a task by its ID.
    
    Args:
        task_id: The task ID to search for
    
    Returns:
        Optional[Dict]: The task if found, None otherwise
    """
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def add_task() -> None:
    """
    Add a new task to the list.
    Implements feature: Add Task
    """
    print("\n=== Add Task ===")
    
    # Get title
    while True:
        title = input("Enter title: ").strip()
        is_valid, error_msg = validate_title(title)
        if is_valid:
            break
        print(error_msg)
    
    # Get description
    while True:
        description = input("Enter description (optional, press Enter to skip): ").strip()
        is_valid, error_msg = validate_description(description)
        if is_valid:
            break
        print(error_msg)
    
    # Create task
    task = {
        "id": get_next_id(),
        "title": title,
        "description": description,
        "completed": False,
        "created_at": get_current_timestamp()
    }
    
    tasks.append(task)
    print(f"✓ Task added successfully! (ID: {task['id']})")


def view_all_tasks() -> None:
    """
    Display all tasks in a formatted table.
    Implements feature: View All Tasks
    """
    print("\n=== All Tasks ===")
    
    if not tasks:
        print("No tasks yet. Add your first task!")
        return
    
    # Print table header
    print(f"\n{'ID':<4} | {'Title':<20} | {'Status':<10} | {'Created At'}")
    print("-" * 4 + "-+-" + "-" * 20 + "-+-" + "-" * 10 + "-+-" + "-" * 19)
    
    # Print tasks (sorted by ID)
    sorted_tasks = sorted(tasks, key=lambda x: x["id"])
    for task in sorted_tasks:
        status = "Completed" if task["completed"] else "Pending"
        created_at = format_timestamp(task["created_at"])
        title_display = task["title"][:20] if len(task["title"]) <= 20 else task["title"][:17] + "..."
        print(f"{task['id']:<4} | {title_display:<20} | {status:<10} | {created_at}")
    
    # Print summary
    total = len(tasks)
    pending = sum(1 for task in tasks if not task["completed"])
    completed = total - pending
    print(f"\nTotal: {total} tasks ({pending} pending, {completed} completed)")


def update_task() -> None:
    """
    Update an existing task's title or description.
    Implements feature: Update Task
    """
    print("\n=== Update Task ===")
    
    # Get task ID
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Invalid ID. Please enter a number")
        return
    
    # Find task
    task = find_task_by_id(task_id)
    if not task:
        print("Error: Task not found")
        return
    
    # Display current task
    print("\nCurrent task:")
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status: {'Completed' if task['completed'] else 'Pending'}")
    
    # Get what to update
    while True:
        choice = input("\nWhat to update? (1) Title (2) Description: ").strip()
        if choice == "1":
            # Update title
            while True:
                new_title = input("Enter new title: ").strip()
                is_valid, error_msg = validate_title(new_title)
                if is_valid:
                    task["title"] = new_title
                    print("✓ Task updated successfully!")
                    return
                print(error_msg)
        elif choice == "2":
            # Update description
            while True:
                new_description = input("Enter new description: ").strip()
                is_valid, error_msg = validate_description(new_description)
                if is_valid:
                    task["description"] = new_description
                    print("✓ Task updated successfully!")
                    return
                print(error_msg)
        else:
            print("Error: Please enter 1 or 2")


def delete_task() -> None:
    """
    Delete a task after confirmation.
    Implements feature: Delete Task
    """
    print("\n=== Delete Task ===")
    
    # Get task ID
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Invalid ID. Please enter a number")
        return
    
    # Find task
    task = find_task_by_id(task_id)
    if not task:
        print("Error: Task not found")
        return
    
    # Display task to delete
    print("\nTask to delete:")
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status: {'Completed' if task['completed'] else 'Pending'}")
    
    # Get confirmation
    while True:
        confirm = input(f"\nDelete '{task['title']}'? (y/n): ").strip().lower()
        if confirm == "y":
            tasks.remove(task)
            print("✓ Task deleted successfully!")
            return
        elif confirm == "n":
            print("Deletion cancelled.")
            return
        else:
            print("Error: Please enter 'y' or 'n'")


def mark_complete() -> None:
    """
    Toggle the completion status of a task.
    Implements feature: Mark Complete
    """
    print("\n=== Mark Complete ===")
    
    # Get task ID
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Error: Invalid ID. Please enter a number")
        return
    
    # Find task
    task = find_task_by_id(task_id)
    if not task:
        print("Error: Task not found")
        return
    
    # Toggle status
    task["completed"] = not task["completed"]
    
    # Show message
    if task["completed"]:
        print("✓ Task marked as completed!")
    else:
        print("✓ Task marked as pending!")


def display_menu() -> None:
    """Display the main menu."""
    print("\n" + "=" * 30)
    print("=== Todo Manager ===")
    print("=" * 30)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Exit")
    print("=" * 30)


def main() -> None:
    """
    Main application loop.
    """
    print("Welcome to Todo Manager!")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter choice: ").strip()
            
            if choice == "1":
                add_task()
            elif choice == "2":
                view_all_tasks()
            elif choice == "3":
                update_task()
            elif choice == "4":
                delete_task()
            elif choice == "5":
                mark_complete()
            elif choice == "6":
                print("\nGoodbye!")
                break
            else:
                print("Error: Please enter a number between 1 and 6")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()

