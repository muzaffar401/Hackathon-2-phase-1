# Feature: Update Task

## What It Does

User can update the title or description of an existing task by providing the task ID.

## User Flow

1. User selects "3. Update Task" from menu
2. System asks "Enter task ID to update: "
3. User enters ID
4. System validates ID exists
5. If not found: Show error and return to menu
6. If found: Show current task details
7. System asks "What to update? (1) Title (2) Description: "
8. User selects 1 or 2
9. System asks for new value
10. System validates new value (same rules as Add Task)
11. System updates the task
12. System shows "✓ Task updated successfully!"
13. System returns to main menu

## Error Cases

- If ID doesn't exist → Show "Error: Task not found"
- If ID is not a number → Show "Error: Invalid ID. Please enter a number"
- If user selects invalid option (not 1 or 2) → Show "Error: Please enter 1 or 2"
- If new title is empty → Show "Error: Title cannot be empty"
- If new title > 200 characters → Show "Error: Title too long (max 200 characters)"
- If new description > 1000 characters → Show "Error: Description too long (max 1000 characters)"

## Display Current Task

Before asking what to update, show:
```
Current task:
ID: 1
Title: Buy groceries
Description: Milk and bread
Status: Pending
```

## Example - Update Title

```
Enter task ID to update: 1

Current task:
ID: 1
Title: Buy groceries
Description: Milk and bread
Status: Pending

What to update? (1) Title (2) Description: 1
Enter new title: Buy groceries and fruits
✓ Task updated successfully!
```

## Example - Update Description

```
Enter task ID to update: 1

Current task:
ID: 1
Title: Buy groceries
Description: Milk and bread
Status: Pending

What to update? (1) Title (2) Description: 2
Enter new description: Milk, bread, eggs, and fruits
✓ Task updated successfully!
```

## Example - Error Cases

```
Enter task ID to update: 999
Error: Task not found
```

```
Enter task ID to update: 1
What to update? (1) Title (2) Description: 3
Error: Please enter 1 or 2
```

## Implementation Notes

- Find task by ID in tasks list
- Update only the selected field (title or description)
- Keep other fields unchanged (id, completed, created_at)
- Validate input same as Add Task feature

