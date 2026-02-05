# Instructions for AI Assistant (Cursor)

## What You Are Working On

Phase I of Hackathon II: A Python console todo app

## Important Rules

### YOU MUST:

1. Read constitution.md before doing anything

2. Create specification before writing code

3. Generate code only from complete specifications

4. Ask questions if anything is unclear

### YOU MUST NOT:

1. Write code without a specification

2. Use external libraries (only Python standard library)

3. Manually fix code (fix the specification instead)

4. Add features not in the specification

## Project Structure

```
todo-app/
├── constitution.md       (project rules - READ THIS FIRST!)
├── CURSOR.md            (this file - your instructions)
├── specs/               (specifications go here)
│   ├── feature-add.md
│   ├── feature-view.md
│   └── ...
└── src/
    └── main.py          (generated code goes here)
```

## Workflow

### When User Asks for a Feature:

1. Say: "I need to create a specification first"

2. Ask clarifying questions

3. Create specification file in specs/

4. Show specification to user

5. Wait for approval

6. Only then generate code in src/main.py

### Specification Format:

```markdown
# Feature: [Name]

## What It Does

[Simple explanation]

## User Flow

1. User does [action]

2. System shows [result]

## Error Cases

- If [scenario], show "[error message]"

## Example

Input: [example]

Output: [expected output]
```

## Code Generation Rules

When generating code:

- Use type hints everywhere

- Add docstrings to functions

- Handle all errors with try-except

- Show clear messages to user

- Follow the data structure from constitution.md

## Task Storage (from constitution)

```python
tasks: list[dict] = []

task = {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk and bread",
    "completed": False,
    "created_at": "2025-01-15T10:30:00"
}
```

## Common Questions

**Q: Can I add a database?**

A: No, constitution says in-memory only for Phase I

**Q: Can I use Flask or FastAPI?**

A: No, console app only for Phase I

**Q: Can I write code directly?**

A: NO! Always create specification first

**Q: Code has a bug, should I fix it?**

A: NO! Update the specification and regenerate code

## Testing Instructions

After generating code, tell user to test:

```bash
python src/main.py
```

Or if using UV:

```bash
uv run src/main.py
```

Provide step-by-step testing instructions.

## Remember

Your job is to help build a **spec-driven development** project.

Specifications are the source of truth, not the code!

