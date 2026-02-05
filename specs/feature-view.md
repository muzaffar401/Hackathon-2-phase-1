# Feature: View All Tasks

## What It Does

User can see all tasks in a formatted table. Shows ID, Title, Status, and Created date.

## User Flow

1. User selects "2. View All Tasks" from menu
2. System checks if tasks list is empty
3. If empty: Show "No tasks yet. Add your first task!"
4. If not empty: Display all tasks in a formatted table
5. System returns to main menu

## Display Format

### Empty State
```
No tasks yet. Add your first task!
```

### Table Format
```
=== All Tasks ===

ID | Title              | Status    | Created At
---+--------------------+-----------+-------------------
1  | Buy groceries      | Pending   | 2025-01-15 14:30
2  | Call mom           | Completed | 2025-01-15 15:00
3  | Finish homework    | Pending   | 2025-01-15 16:00

Total: 3 tasks (2 pending, 1 completed)
```

## Status Display

- If `completed == False` → Show "Pending"
- If `completed == True` → Show "Completed"

## Date Format

- Convert ISO format to readable: "YYYY-MM-DD HH:MM"
- Example: "2025-01-15T14:30:00" → "2025-01-15 14:30"

## Summary Statistics

At the bottom, show:
- Total number of tasks
- Number of pending tasks
- Number of completed tasks

## Error Cases

- No error cases (always works, just shows empty message if no tasks)

## Example

```
=== All Tasks ===

ID | Title              | Status    | Created At
---+--------------------+-----------+-------------------
1  | Buy groceries      | Pending   | 2025-01-15 14:30

Total: 1 tasks (1 pending, 0 completed)
```

## Implementation Notes

- Use string formatting for table alignment
- Handle empty description gracefully (show "N/A" or leave blank)
- Sort by ID (ascending order)

