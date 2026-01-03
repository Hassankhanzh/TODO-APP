# Phase I: In-Memory Python Console-Based Todo Application

A fully functional command-line Todo application that stores all data in memory using Python data structures. This is the first phase of a multi-phase project demonstrating spec-driven development.

## Overview

**Status**: ✅ Phase I Complete
**Language**: Python 3.13+
**Storage**: In-memory only (no persistence)
**Architecture**: Clean separation of concerns (models, services, CLI)

## Quick Start

### Prerequisites

- Python 3.13 or higher
- UV (Python environment manager)

### Running the Application

```bash
# From the backend directory
cd backend
python main.py
```

You should see:

```
Todo Application (Phase I - In-Memory)
Type 'help' for available commands.

todo>
```

## Available Commands

| Command | Usage | Description |
|---------|-------|-------------|
| `list` | `list` | View all tasks with their status |
| `add` | `add "Task title"` | Create a new task |
| `complete` | `complete <ID>` | Mark a task as completed |
| `update` | `update <ID> "New title"` | Change a task's title |
| `delete` | `delete <ID>` | Delete a task |
| `help` | `help` | Show available commands |
| `exit`/`quit` | `exit` or `quit` | Exit the application |

## Example Workflow

```bash
todo> add "Buy groceries"
[OK] Task added: [1] [ ]   Buy groceries

todo> add "Call dentist"
[OK] Task added: [2] [ ]   Call dentist

todo> list
Tasks:
  [1] [ ]   Buy groceries
  [2] [ ]   Call dentist

todo> complete 1
[OK] Task marked complete: [1] [DONE] Buy groceries

todo> list
Tasks:
  [1] [DONE] Buy groceries
  [2] [ ]   Call dentist

todo> update 2 "Call dentist at 2pm"
[OK] Task updated: [2] [ ]   Call dentist at 2pm

todo> delete 1
[OK] Task deleted: [1] [DONE] Buy groceries

todo> list
Tasks:
  [2] [ ]   Call dentist at 2pm

todo> exit
[OK] Goodbye!
```

## Features Implemented

✅ **Add Task**: Create new tasks with unique auto-incrementing IDs
✅ **View Tasks**: Display all tasks with ID, status ([DONE] or [ ]), and title
✅ **Mark Complete**: Update task status to completed
✅ **Update Title**: Change a task's title (preserves ID and status)
✅ **Delete Task**: Remove tasks from the list
✅ **Input Validation**: Validates titles (non-empty, max 500 chars) and task IDs
✅ **Error Handling**: Clear, user-friendly error messages
✅ **Help Command**: Shows available commands and examples

## Project Structure

```
backend/
├── main.py                          # Entry point with REPL loop
├── pyproject.toml                   # Python project configuration
├── README.md                        # This file
├── models/
│   ├── __init__.py
│   └── task.py                      # Task entity and TaskList manager
├── services/
│   ├── __init__.py
│   └── todo_service.py              # Business logic service layer
└── cli/
    ├── __init__.py
    ├── input_parser.py              # CLI command parsing
    └── output_formatter.py          # Console output formatting
```

## Architecture

### Clean Separation of Concerns

**models/task.py**
- `Task` dataclass: Represents a single todo item (id, title, is_completed)
- `TaskList` manager: In-memory collection with CRUD operations
- No I/O or CLI awareness; pure domain logic

**services/todo_service.py**
- `TodoService`: High-level business logic wrapper
- Delegates to TaskList manager
- Returns semantic error messages
- No CLI or I/O; pure business logic

**cli/input_parser.py**
- `InputParser`: Parses raw command strings
- Validates command syntax and arguments
- Returns structured `Command` objects

**cli/output_formatter.py**
- `OutputFormatter`: Formats task lists and messages
- Console output formatting only
- No business logic

**main.py**
- REPL loop: Read → Parse → Execute → Format → Display
- Initializes services and imports all modules
- Routes commands to appropriate handlers

## Data Storage

All todo data is stored exclusively in memory using Python dictionaries:

```python
tasks: dict[int, Task] = {}      # id → Task mapping
next_id: int = 1                  # Auto-incrementing ID counter
```

**Important**: All data is lost when the application exits. This is intentional for Phase I scope.

## Testing

The application has been manually tested against all user stories:

- ✅ **US1 (View)**: Launch app → view empty list → view populated list
- ✅ **US2 (Add)**: Add multiple tasks → verify unique IDs assigned
- ✅ **US3 (Complete)**: Mark tasks complete → verify status updates and idempotent behavior
- ✅ **US4 (Update)**: Update titles → verify ID and status preserved
- ✅ **US5 (Delete)**: Delete tasks → verify removal from list

## Error Handling

The application handles errors gracefully:

- **Empty input**: Prompts user to enter a command
- **Invalid commands**: Shows error message and suggests using `help`
- **Invalid arguments**: Displays specific error (e.g., "Task not found")
- **Empty titles**: Rejects with message "Task title cannot be empty."
- **Invalid task IDs**: Shows user-friendly message with link to `list` command
- **Unexpected errors**: Caught and displayed without crashing

## Constraints (Phase I)

✓ Python 3.13+ only
✓ In-memory storage only (no files, no databases)
✓ Standard library only (no external dependencies)
✓ Console-based interface (no GUI, no web, no API)
✓ Single-threaded REPL loop
✓ No persistence between application runs

## Next Steps

Phase II will introduce:
- Database persistence using SQLModel + Neon DB
- Full-stack web application using Next.js (frontend) + FastAPI (backend)
- REST API endpoints for todo management

---

**Phase I Status**: ✅ Complete
**All 5 Core Features**: ✅ Implemented and Tested
**Ready for Phase II**: ✅ Yes
