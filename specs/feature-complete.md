# Feature: Mark Complete / Toggle Complete Status

## What It Does

User can toggle the completion status of a task. If task is pending, mark it as completed. If task is completed, mark it as pending.

## User Flow

1. User selects "5. Mark Complete" from menu
2. System asks "Enter task ID: "
3. User enters ID
4. System validates ID exists
5. If not found: Show error and return to menu
6. If found: Check current status
7. Toggle status (False → True, True → False)
8. Show appropriate message based on new status
9. System returns to main menu

## Error Cases

- If ID doesn't exist → Show "Error: Task not found"
- If ID is not a number → Show "Error: Invalid ID. Please enter a number"

## Status Messages

- If task was pending and now completed → Show "✓ Task marked as completed!"
- If task was completed and now pending → Show "✓ Task marked as pending!"

## Display Current Status

Before toggling, optionally show:
```
Current status: Pending
```

After toggling, show:
```
✓ Task marked as completed!
```

## Example - Mark as Completed

```
Enter task ID: 1
✓ Task marked as completed!
```

## Example - Mark as Pending

```
Enter task ID: 1
✓ Task marked as pending!
```

## Example - Error Case

```
Enter task ID: 999
Error: Task not found
```

## Implementation Notes

- Find task by ID in tasks list
- Toggle the `completed` field (True ↔ False)
- Keep all other fields unchanged
- Simple toggle operation - no confirmation needed

