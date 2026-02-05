# Feature: Delete Task

## What It Does

User can delete a task by providing the task ID. System asks for confirmation before deleting.

## User Flow

1. User selects "4. Delete Task" from menu
2. System asks "Enter task ID to delete: "
3. User enters ID
4. System validates ID exists
5. If not found: Show error and return to menu
6. If found: Show task details
7. System asks "Delete 'Task Title'? (y/n): "
8. User enters 'y' or 'n'
9. If 'y': Delete task and show success message
10. If 'n': Cancel and return to menu
11. System returns to main menu

## Error Cases

- If ID doesn't exist → Show "Error: Task not found"
- If ID is not a number → Show "Error: Invalid ID. Please enter a number"
- If confirmation is not 'y' or 'n' → Show "Error: Please enter 'y' or 'n'"

## Display Task Before Deletion

Show task details before asking for confirmation:
```
Task to delete:
ID: 1
Title: Buy groceries
Description: Milk and bread
Status: Pending
```

## Confirmation Message

Show task title in confirmation:
```
Delete 'Buy groceries'? (y/n): 
```

## Success Message

After deletion:
```
✓ Task deleted successfully!
```

## Example - Successful Deletion

```
Enter task ID to delete: 1

Task to delete:
ID: 1
Title: Buy groceries
Description: Milk and bread
Status: Pending

Delete 'Buy groceries'? (y/n): y
✓ Task deleted successfully!
```

## Example - Cancelled Deletion

```
Enter task ID to delete: 1

Task to delete:
ID: 1
Title: Buy groceries
Description: Milk and bread
Status: Pending

Delete 'Buy groceries'? (y/n): n
Deletion cancelled.
```

## Example - Error Cases

```
Enter task ID to delete: 999
Error: Task not found
```

```
Enter task ID to delete: 1
Delete 'Buy groceries'? (y/n): maybe
Error: Please enter 'y' or 'n'
Delete 'Buy groceries'? (y/n): n
Deletion cancelled.
```

## Implementation Notes

- Find task by ID in tasks list
- Remove task from tasks list
- Case-insensitive confirmation ('Y', 'y', 'N', 'n' all work)
- After deletion, remaining tasks keep their IDs (don't renumber)

