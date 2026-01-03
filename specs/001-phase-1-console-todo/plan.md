# Implementation Plan: Phase I – In-Memory Python Console-Based Todo Application

**Branch**: `001-phase-1-console-todo` | **Date**: 2026-01-03 | **Spec**: [specs/001-phase-1-console-todo/spec.md](spec.md)
**Input**: Feature specification from Phase I requirement; 5 core operations; in-memory storage; Python 3.13+; UV for dependency management

## Summary

Build a console-based, in-memory Todo application that demonstrates spec-driven development. The app accepts CLI commands (add, view, complete, update, delete) and stores all task data in Python data structures with no persistence layer. The implementation follows a clean architecture pattern with separation of concerns: domain model (Task/TaskList), command dispatcher, and CLI I/O handlers. All code is generated through the agentic workflow (spec → plan → tasks → implement) to showcase disciplined software development.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: UV (dependency/environment manager); Python standard library only
**Storage**: In-memory data structures (lists/dicts); N/A (no database, no files)
**Testing**: Manual CLI validation; no automated test framework (testing introduced in Phase II)
**Target Platform**: Linux/macOS/Windows command-line console
**Project Type**: Single console application
**Performance Goals**: Instant command response (<100ms); support 100+ tasks in memory
**Constraints**: No file I/O, no external APIs, no concurrency, single-threaded
**Scale/Scope**: Single user session; tasks stored only during runtime

## Constitution Check

✅ **PASS**: All Phase I constraints satisfied:
- ✓ Python 3.13+ specified
- ✓ UV for dependency management (zero external dependencies)
- ✓ No file I/O or database access
- ✓ Single-threaded console application
- ✓ No external API calls
- ✓ In-memory storage only
- ✓ Aligns with principle: "Correctness Over Cleverness" (readable, explicit)
- ✓ Aligns with principle: "Phase Independence" (fully self-contained)
- ✓ Aligns with principle: "Simplicity First" (monolithic in-memory design)

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-1-console-todo/
├── spec.md                  # Feature specification (user stories, requirements)
├── plan.md                  # This file (implementation architecture)
├── data-model.md            # Task domain model, Task List collection, status lifecycle
├── quickstart.md            # Setup, run, and basic usage guide
├── contracts/               # CLI command contracts (syntax, input, output)
│   ├── add-task.md
│   ├── view-tasks.md
│   ├── complete-task.md
│   ├── update-task.md
│   └── delete-task.md
└── checklists/
    └── requirements.md      # Quality validation checklist
```

### Source Code (repository root)

```text
backend/                    # Phase I console application
├── main.py                # Entry point; command dispatcher and REPL loop
├── models/                # Domain model
│   ├── __init__.py
│   └── task.py           # Task class, TaskList manager, status enums
├── services/             # Business logic
│   ├── __init__.py
│   └── todo_service.py   # Operations: create, read, update, delete, mark_complete
├── cli/                  # CLI I/O handlers
│   ├── __init__.py
│   ├── input_parser.py   # Parse CLI commands and arguments
│   └── output_formatter.py # Format task list and messages for console display
└── pyproject.toml         # UV/pip configuration; Python 3.13+ requirement

(tests/ directory deferred to Phase II - not in Phase I scope)
```

**Structure Decision**: Single console application within `backend/` directory. Minimal structure emphasizes simplicity while establishing clear separation of concerns (models, services, CLI handlers). `main.py` serves as the integration point and REPL loop. All code is Python standard library only.

## In-Memory Domain Model

### Task Entity
```
Task:
  - id: int (unique, auto-incrementing, assigned at creation)
  - title: str (non-empty, mutable)
  - is_completed: bool (default: False, mutable)
  - created_at: (optional for Phase I)

Status Lifecycle:
  - New task → is_completed = False (initial state)
  - User marks complete → is_completed = True
  - User can revert (if update allows) or delete at any time
```

### TaskList Manager (In-Memory Collection)
```
TaskList:
  - tasks: dict[int, Task] (keyed by ID for O(1) lookup)
  - next_id: int (auto-incrementing counter)

Operations:
  - create_task(title: str) → Task (generates new ID, returns task)
  - get_all_tasks() → list[Task] (in creation order)
  - get_task(id: int) → Task | None
  - update_task(id: int, title: str) → Task | Error
  - mark_complete(id: int, completed: bool) → Task | Error
  - delete_task(id: int) → bool (True if deleted, False if not found)
```

## CLI Command Flow & Architecture

### Command Dispatcher Pattern
```
main.py REPL Loop:
  1. Print prompt ("todo> ")
  2. Capture user input (command + arguments)
  3. Parse command via input_parser.py
  4. Route to todo_service.py operation
  5. Format output via output_formatter.py
  6. Display result and return to step 1

Command Syntax (to be detailed in contracts/):
  - list              → Show all tasks
  - add "Title"       → Create new task
  - complete <id>     → Mark task complete
  - update <id> "New Title" → Update task title
  - delete <id>       → Remove task
  - help              → Show command reference
  - exit/quit         → Terminate app
```

### Separation of Concerns

**models/task.py**
- Task dataclass (id, title, is_completed)
- TaskList manager (CRUD operations on in-memory dict)
- Status validation (enum or constants)
- No I/O, no CLI awareness

**services/todo_service.py**
- High-level operations (create_task, mark_task_complete, etc.)
- Delegates to TaskList manager
- Returns results or errors with semantic meaning
- No CLI or I/O; pure business logic

**cli/input_parser.py**
- Parse raw user input (string) into command + args
- Validate syntax (command exists, correct arg count)
- Return structured command object or error
- No task data awareness

**cli/output_formatter.py**
- Format task list for console (table, columns, status indicators)
- Format success/error messages
- No business logic; pure formatting

**main.py**
- Import all modules
- Initialize TaskList and TodoService
- REPL loop: prompt → parse → execute → format → display

## Implementation Phases

### Phase 0: Setup & Project Structure
- Create `backend/` directory
- Create subdirectories: `models/`, `services/`, `cli/`
- Initialize `pyproject.toml` with Python 3.13+ requirement
- Set up UV configuration
- Create `main.py` skeleton (REPL loop structure)

### Phase 1: Domain Model & Services
- Implement `models/task.py`: Task class, TaskList manager, CRUD operations
- Implement `services/todo_service.py`: High-level business logic operations
- Ensure all operations are deterministic and well-defined
- Add basic error handling (invalid ID, empty title, etc.)

### Phase 2: CLI Infrastructure
- Implement `cli/input_parser.py`: Command parsing and validation
- Implement `cli/output_formatter.py`: Console output formatting
- Connect parser → service → formatter in main.py

### Phase 3: Integration & REPL
- Complete `main.py` REPL loop
- Wire all components together
- Add user-friendly prompts and help text

### Phase 4: Validation & Edge Cases
- Test all 5 user stories via manual CLI runs
- Validate edge cases (invalid IDs, empty strings, rapid commands, etc.)
- Ensure error messages are clear and helpful
- Verify in-memory constraint (no file I/O)

## Command Contracts (Summary)

Each command is detailed in `contracts/` subdirectory:

| Command | Syntax | Input | Output |
|---------|--------|-------|--------|
| list | `list` | (none) | Task list (empty msg if no tasks) |
| add | `add "Title text"` | Task title (string) | Confirmation with task ID |
| complete | `complete <id>` | Task ID (integer) | Confirmation with updated task |
| update | `update <id> "New Title"` | ID + new title | Confirmation with updated task |
| delete | `delete <id>` | Task ID (integer) | Confirmation of deletion |
| help | `help` | (none) | Command reference |
| exit | `exit` or `quit` | (none) | Exit message + shutdown |

**Error Responses** (consistent format):
- Invalid command: "Unknown command. Type 'help' for available commands."
- Invalid ID: "Task not found (ID: {id}). Type 'list' to see available tasks."
- Empty title: "Task title cannot be empty."
- Syntax error: "Invalid syntax. Type 'help' for usage."

## Data Flow Example: Adding a Task

```
User Input: add "Buy groceries"
    ↓
input_parser.parse("add \"Buy groceries\"")
    → Command(cmd="add", args=["Buy groceries"])
    ↓
todo_service.create_task("Buy groceries")
    → TaskList.create_task("Buy groceries")
    → Task(id=1, title="Buy groceries", is_completed=False)
    ↓
output_formatter.format_success("Task added", task)
    → "Task added: [1] Buy groceries (not completed)"
    ↓
Display to user
```

## Key Design Decisions

1. **No Persistence by Design**: Data loss on exit is acceptable for Phase I and explicitly documented. This simplifies implementation and reinforces the "in-memory only" constraint.

2. **Single-File Entry Point**: `main.py` is the only executable. All operations are initiated from this file, making the system easy to understand and test.

3. **Dict-Based TaskList**: Using `dict[int, Task]` provides O(1) lookup by ID; maintaining insertion order ensures tasks appear in creation order when listed.

4. **Stateless Operations**: All service methods are pure (no hidden state); operations depend only on input parameters.

5. **Clear Error Messages**: Every error provides actionable guidance (e.g., "Type 'list' to see available tasks").

6. **Minimal Dependencies**: Zero external packages; only Python 3.13+ standard library. UV manages the environment but adds no runtime dependencies.

## Success Criteria Alignment

- ✅ **SC-001**: All 5 operations (view, add, complete, update, delete) fully implemented
- ✅ **SC-002**: Complete workflow testable in under 2 minutes via manual CLI runs
- ✅ **SC-003**: In-memory constraint enforced; no file I/O or database access
- ✅ **SC-004**: Clear feedback for all operations; descriptive error messages
- ✅ **SC-005**: Clean code structure with clear separation of concerns
- ✅ **SC-006**: All 5 user stories independently testable (each operates on TaskList)
- ✅ **SC-007**: Specification, plan, tasks, and implementation artifacts documented and reviewable
- ✅ **SC-008**: No external dependencies beyond Python 3.13+ stdlib + UV

## Risks & Mitigation

| Risk | Mitigation |
|------|-----------|
| Command parsing edge cases (quoted strings, multiple args) | Comprehensive input validation in parser; test with quoted titles |
| Task ID collision or gaps | Use auto-incrementing counter; document as sequential |
| User confusion about commands | Provide detailed help command; clear prompts |
| Accidental data loss (no persistence) | Document this clearly in README and startup message |

## Next Steps

1. **Define Data Model Contract** (`data-model.md`): Detailed Task and TaskList class definitions
2. **Define CLI Contracts** (`contracts/`): Exact command syntax, input/output format for each operation
3. **Generate Tasks** (`/sp.tasks`): Break into specific, testable implementation tasks
4. **Implement** (`/sp.implement`): Generate code using agentic workflow
5. **Validate** (`/sp.checklist`): Manual testing against all 5 user stories

