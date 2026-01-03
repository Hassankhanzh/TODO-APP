# Quickstart: Phase I Todo Application

**Updated**: 2026-01-03
**Status**: Phase I - In-Memory Console Application

## Prerequisites

- Python 3.13 or higher
- UV (Python environment and package manager)
- Command-line terminal (bash, zsh, PowerShell, cmd)

## Setup

### 1. Navigate to Project Directory

```bash
cd backend/
```

### 2. Initialize Python Environment with UV

```bash
# Create virtual environment (if not already created)
uv venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate

# On Windows (PowerShell):
.\.venv\Scripts\Activate.ps1

# On Windows (cmd):
.venv\Scripts\activate.bat
```

### 3. Install Dependencies

```bash
# Phase I: No external dependencies required (standard library only)
# If pyproject.toml exists, sync dependencies:
uv sync
```

## Running the Application

### Start the Application

```bash
# From backend/ directory (with venv activated):
python main.py
```

### Expected Output

```
Todo Application (Phase I - In-Memory)
Type 'help' for available commands.

todo>
```

## Basic Usage Examples

### Example 1: Create and View Tasks

```bash
todo> add "Buy groceries"
✓ Task added: [1] Buy groceries

todo> add "Call dentist"
✓ Task added: [2] Call dentist

todo> list
Tasks:
[1]   Buy groceries
[2]   Call dentist

todo>
```

### Example 2: Mark Task Complete

```bash
todo> complete 1
✓ Task marked complete: [1] Buy groceries

todo> list
Tasks:
[1] ✓ Buy groceries
[2]   Call dentist

todo>
```

### Example 3: Update Task Title

```bash
todo> update 1 "Buy groceries and cook dinner"
✓ Task updated: [1] Buy groceries and cook dinner

todo> list
Tasks:
[1] ✓ Buy groceries and cook dinner
[2]   Call dentist

todo>
```

### Example 4: Delete Task

```bash
todo> delete 1
✓ Task deleted: [1] Buy groceries and cook dinner

todo> list
Tasks:
[2]   Call dentist

todo>
```

## Available Commands

| Command | Usage | Description |
|---------|-------|-------------|
| `list` | `todo> list` | View all tasks |
| `add` | `todo> add "Task title"` | Create a new task |
| `complete` | `todo> complete <ID>` | Mark task as completed |
| `update` | `todo> update <ID> "New title"` | Change task title |
| `delete` | `todo> delete <ID>` | Delete a task |
| `help` | `todo> help` | Show command reference |
| `exit` | `todo> exit` | Exit application |

## Complete Workflow

```bash
# Start application
python main.py
Todo Application (Phase I - In-Memory)
Type 'help' for available commands.

# Create tasks
todo> add "Wake up early"
✓ Task added: [1] Wake up early

todo> add "Drink coffee"
✓ Task added: [2] Drink coffee

todo> add "Check email"
✓ Task added: [3] Check email

# View all tasks
todo> list
Tasks:
[1]   Wake up early
[2]   Drink coffee
[3]   Check email

# Complete first task
todo> complete 1
✓ Task marked complete: [1] Wake up early

# Update second task
todo> update 2 "Make espresso"
✓ Task updated: [2] Make espresso

# View updated list
todo> list
Tasks:
[1] ✓ Wake up early
[2]   Make espresso
[3]   Check email

# Delete completed task
todo> delete 1
✓ Task deleted: [1] Wake up early

# Final view
todo> list
Tasks:
[2]   Make espresso
[3]   Check email

# Exit
todo> exit
Goodbye!

```

## Data Persistence

⚠️ **Important**: Phase I has no data persistence. All tasks are stored in memory only and are **lost when the application exits**. This is intentional for Phase I scope.

If you need tasks to persist beyond application exit, you'll need Phase II (which introduces database storage).

## Troubleshooting

### Issue: Python 3.13 Not Found

**Solution**: Ensure Python 3.13+ is installed:
```bash
python --version
# or
python3 --version
```

If not installed, download from [python.org](https://www.python.org).

### Issue: UV Command Not Found

**Solution**: Install UV:
```bash
pip install uv
```

### Issue: Virtual Environment Not Activated

**Solution**: Verify `.venv` folder exists and activate:
```bash
# macOS/Linux
source .venv/bin/activate

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Windows (cmd)
.venv\Scripts\activate.bat
```

### Issue: Module Not Found Errors

**Solution**: Ensure you're in the `backend/` directory and virtual environment is activated:
```bash
pwd  # or 'cd' on Windows to check current directory
which python  # or 'where python' on Windows
```

## Testing the Application Manually

### Test User Story 1: View Tasks
```bash
todo> list
No tasks yet. Use 'add' to create one.

todo> add "First task"
✓ Task added: [1] First task

todo> list
Tasks:
[1]   First task
```

### Test User Story 2: Add Task
```bash
todo> add "Buy milk"
✓ Task added: [1] Buy milk

todo> add "Buy bread"
✓ Task added: [2] Buy bread

todo> list
Tasks:
[1]   Buy milk
[2]   Buy bread
```

### Test User Story 3: Mark Complete
```bash
todo> complete 1
✓ Task marked complete: [1] Buy milk

todo> list
Tasks:
[1] ✓ Buy milk
[2]   Buy bread
```

### Test User Story 4: Update Title
```bash
todo> update 2 "Buy whole wheat bread"
✓ Task updated: [2] Buy whole wheat bread

todo> list
Tasks:
[1] ✓ Buy milk
[2]   Buy whole wheat bread
```

### Test User Story 5: Delete Task
```bash
todo> delete 1
✓ Task deleted: [1] Buy milk

todo> list
Tasks:
[2]   Buy whole wheat bread
```

## Next Steps

1. **For Learning**: Review the specification (`spec.md`) and plan (`plan.md`) to understand requirements and architecture
2. **For Development**: Check out the implementation tasks (`tasks.md`) to see what needs to be built
3. **For Phase II**: When in-memory is fully tested, Phase II will add database persistence using SQLModel + Neon

## Support

For detailed information on:
- **Spec**: See `specs/001-phase-1-console-todo/spec.md`
- **Plan**: See `specs/001-phase-1-console-todo/plan.md`
- **Data Model**: See `specs/001-phase-1-console-todo/data-model.md`
- **CLI Commands**: See `specs/001-phase-1-console-todo/contracts/commands.md`
- **Tasks**: See `specs/001-phase-1-console-todo/tasks.md`

