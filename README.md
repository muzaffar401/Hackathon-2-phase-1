# Todo Console App - Phase I

A simple command-line todo application built for Hackathon II Phase I. This app allows you to manage your tasks directly from the terminal with 5 core features.

## Features

1. **Add Task** - Create new tasks with title and optional description
2. **View All Tasks** - Display all tasks in a formatted table with status and creation date
3. **Update Task** - Modify task title or description
4. **Delete Task** - Remove tasks with confirmation
5. **Mark Complete** - Toggle task completion status

## Project Structure

```
todo-app/
├── constitution.md       # Project rules and guidelines
├── CURSOR.md            # Instructions for AI assistant
├── README.md            # This file
├── pyproject.toml       # Python project configuration
├── specs/               # Feature specifications
│   ├── feature-add.md
│   ├── feature-view.md
│   ├── feature-update.md
│   ├── feature-delete.md
│   └── feature-complete.md
└── src/
    └── main.py          # Main application code
```

## Prerequisites

- Python 3.13 or higher
- UV (optional, for modern Python project management)

## Installation

### Option 1: Using UV (Recommended)

1. Install UV:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Navigate to project directory:
   ```bash
   cd todo-app
   ```

3. Run the application:
   ```bash
   uv run src/main.py
   ```

### Option 2: Using Python Directly

1. Navigate to project directory:
   ```bash
   cd todo-app
   ```

2. Run the application:
   ```bash
   python src/main.py
   ```

   Or on some systems:
   ```bash
   python3 src/main.py
   ```

## Usage

### Starting the Application

Run the application using one of the methods above. You'll see the main menu:

```
==============================
=== Todo Manager ===
==============================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Exit
==============================
```

### Adding a Task

1. Select option `1` from the menu
2. Enter a title (required, max 200 characters)
3. Enter a description (optional, press Enter to skip, max 1000 characters)
4. Task will be created with an auto-generated ID

**Example:**
```
Enter title: Buy groceries
Enter description (optional, press Enter to skip): Milk, eggs, bread
✓ Task added successfully! (ID: 1)
```

### Viewing All Tasks

1. Select option `2` from the menu
2. All tasks will be displayed in a formatted table

**Example Output:**
```
=== All Tasks ===

ID   | Title              | Status    | Created At
-----+--------------------+-----------+-------------------
1    | Buy groceries      | Pending   | 2025-01-15 14:30
2    | Call mom           | Completed | 2025-01-15 15:00

Total: 2 tasks (1 pending, 1 completed)
```

### Updating a Task

1. Select option `3` from the menu
2. Enter the task ID to update
3. Choose what to update: Title (1) or Description (2)
4. Enter the new value

**Example:**
```
Enter task ID to update: 1

Current task:
ID: 1
Title: Buy groceries
Description: Milk, eggs, bread
Status: Pending

What to update? (1) Title (2) Description: 1
Enter new title: Buy groceries and fruits
✓ Task updated successfully!
```

### Deleting a Task

1. Select option `4` from the menu
2. Enter the task ID to delete
3. Confirm deletion by entering `y` or `n`

**Example:**
```
Enter task ID to delete: 1

Task to delete:
ID: 1
Title: Buy groceries
Description: Milk, eggs, bread
Status: Pending

Delete 'Buy groceries'? (y/n): y
✓ Task deleted successfully!
```

### Marking a Task as Complete

1. Select option `5` from the menu
2. Enter the task ID
3. The task status will be toggled (Pending ↔ Completed)

**Example:**
```
Enter task ID: 1
✓ Task marked as completed!
```

## Error Handling

The application handles various error cases:

- **Empty title**: Shows "Error: Title cannot be empty"
- **Title too long**: Shows "Error: Title too long (max 200 characters)"
- **Description too long**: Shows "Error: Description too long (max 1000 characters)"
- **Invalid task ID**: Shows "Error: Task not found"
- **Invalid menu choice**: Shows "Error: Please enter a number between 1 and 6"
- **Invalid input type**: Shows appropriate error messages

## Data Structure

Each task is stored with the following structure:

```python
{
    "id": 1,                    # Auto-incremented integer
    "title": "Buy groceries",   # Required string (max 200 chars)
    "description": "Milk...",   # Optional string (max 1000 chars)
    "completed": False,         # Boolean (True/False)
    "created_at": "2025-01-15T14:30:00"  # ISO 8601 timestamp
}
```

## Technical Details

- **Language**: Python 3.13
- **Dependencies**: None (uses only Python standard library)
- **Storage**: In-memory (tasks are lost when application closes)
- **Type Hints**: Full type annotations throughout
- **Documentation**: Comprehensive docstrings for all functions

## Development Approach

This project follows a **specification-driven development** approach:

1. Specifications are created first in the `specs/` directory
2. Code is generated based on complete specifications
3. If bugs are found, specifications are updated (not code manually fixed)
4. Specifications serve as the source of truth

## Testing

To test the application, try these scenarios:

1. ✅ Add a task with only title
2. ✅ Add a task with title and description
3. ✅ View empty task list
4. ✅ View tasks after adding some
5. ✅ Update a task title
6. ✅ Update a task description
7. ✅ Delete a task
8. ✅ Mark a task as complete
9. ✅ Toggle a completed task back to pending
10. ✅ Try invalid inputs (empty title, invalid ID, etc.)

## Future Enhancements (Not in Phase I)

- Database persistence
- Web interface
- Task categories/tags
- Due dates
- Search functionality
- Export/Import tasks

## License

This project is created for educational purposes as part of Hackathon II Phase I.

## Author

Built following the Hackathon II Phase I guidelines with specification-driven development.

---

**Note**: This is Phase I of the hackathon project. Tasks are stored in memory and will be lost when the application is closed.

