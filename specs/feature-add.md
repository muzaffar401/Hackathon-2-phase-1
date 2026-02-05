# Feature: Add Task

## What It Does

User can create a new todo task with title and optional description. The system automatically assigns an ID and timestamp.

## User Flow

1. User selects "1. Add Task" from menu
2. System asks "Enter title: "
3. User enters title (e.g., "Buy groceries")
4. System validates title (not empty, not only spaces, max 200 characters)
5. System asks "Enter description (optional, press Enter to skip): "
6. User enters description OR presses Enter
7. System validates description (max 1000 characters if provided)
8. System saves task with auto-generated ID
9. System shows "✓ Task added successfully! (ID: 1)"
10. System returns to main menu

## Error Cases

- If user enters empty title (just presses Enter) → Show "Error: Title cannot be empty"
- If title contains only spaces → Show "Error: Title cannot be empty"
- If title > 200 characters → Show "Error: Title too long (max 200 characters)"
- If description > 1000 characters → Show "Error: Description too long (max 1000 characters)"

## Data Structure

```python
task = {
    "id": 1,  # Auto-increment starting from 1
    "title": "Buy groceries",
    "description": "Milk and bread",  # Can be empty string if skipped
    "completed": False,
    "created_at": "2025-01-15T10:30:00"  # ISO format datetime string
}
```

## ID Generation

- First task gets ID = 1
- Each new task gets ID = max(existing_ids) + 1
- If no tasks exist, start with ID = 1

## Timestamp Format

- Use ISO 8601 format: "YYYY-MM-DDTHH:MM:SS"
- Example: "2025-01-15T14:30:00"
- Use current system time when task is created

## Example

```
Enter title: Buy groceries
Enter description (optional, press Enter to skip): Milk and bread
✓ Task added successfully! (ID: 1)
```

## Example with Error

```
Enter title: 
Error: Title cannot be empty
Enter title: Buy groceries
Enter description (optional, press Enter to skip): 
✓ Task added successfully! (ID: 1)
```

## Implementation Notes

- Title validation: strip whitespace and check if empty
- Description can be empty string if user skips
- ID should be unique and sequential
- Store task in global tasks list

