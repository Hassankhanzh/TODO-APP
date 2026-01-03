# CLI Command Contracts: Phase I Todo Application

**Date**: 2026-01-03
**Scope**: Console-based command interface for all 5 core operations

## Overview

The Todo application provides a command-line interface (REPL loop) where users enter commands at a prompt (`todo> `). Each command is parsed into a command name and arguments, executed by the service layer, and results are formatted for console display.

### General Format

```
todo> <COMMAND> [ARGUMENTS]
```

- **COMMAND**: Name of operation (list, add, complete, update, delete, help, exit)
- **ARGUMENTS**: Command-specific parameters (task ID, title, etc.)
- **Case Insensitivity**: Commands should be case-insensitive (e.g., "ADD", "Add", "add" all valid)
- **Whitespace**: Leading/trailing whitespace trimmed from command and arguments

---

## Command Reference

### 1. LIST (View All Tasks)

**Purpose**: Display all tasks with their ID, title, and completion status.

**Syntax**:
```
todo> list
```

**Input**: None

**Output**:

*If tasks exist*:
```
Tasks:
[1] ✓ Buy groceries
[2]   Call dentist
[3] ✓ Book doctor appointment
```

*If no tasks exist*:
```
No tasks yet. Use 'add' to create one.
```

**Acceptance Criteria**:
- ✓ Command displays all tasks in creation order
- ✓ Completed tasks marked with checkmark (✓) or [DONE]
- ✓ Incomplete tasks marked with space ( ) or [ ]
- ✓ Each task shows [ID] STATUS TITLE
- ✓ Empty list displays user-friendly message

**Example Workflow**:
```
todo> add "Buy milk"
✓ Task added: [1] Buy milk

todo> add "Walk dog"
✓ Task added: [2] Walk dog

todo> complete 1
✓ Task marked complete: [1] Buy milk

todo> list
Tasks:
[1] ✓ Buy milk
[2]   Walk dog

todo>
```

---

### 2. ADD (Create New Task)

**Purpose**: Create a new task with a given title and assign a unique ID.

**Syntax**:
```
todo> add "<TITLE>"
```

**Input**:
- **TITLE** (required): Non-empty string in double quotes; max 500 characters

**Output** (success):
```
✓ Task added: [<ID>] <TITLE>
```

**Output** (error):
```
❌ Task title cannot be empty.
```

or

```
❌ Task title exceeds 500 characters.
```

**Acceptance Criteria**:
- ✓ Command creates task with new unique ID
- ✓ Task is marked as incomplete (is_completed = False)
- ✓ Confirmation includes task ID and title
- ✓ Empty titles are rejected
- ✓ Titles exceeding 500 chars are rejected
- ✓ Quoted title allows spaces and special characters

**Example Workflow**:
```
todo> add "Buy groceries and cook dinner"
✓ Task added: [1] Buy groceries and cook dinner

todo> add "Call dentist"
✓ Task added: [2] Call dentist

todo> add ""
❌ Task title cannot be empty.

todo> add "x"
✓ Task added: [3] x

todo> list
Tasks:
[1]   Buy groceries and cook dinner
[2]   Call dentist
[3]   x

todo>
```

---

### 3. COMPLETE (Mark Task as Complete)

**Purpose**: Mark a task as completed.

**Syntax**:
```
todo> complete <ID>
```

**Input**:
- **ID** (required): Positive integer; must be valid task ID

**Output** (success):
```
✓ Task marked complete: [<ID>] <TITLE>
```

**Output** (error):
```
❌ Task not found (ID: <ID>). Type 'list' to see available tasks.
```

or

```
❌ Invalid task ID: <ID>. Please provide a positive integer.
```

**Acceptance Criteria**:
- ✓ Command updates task's is_completed to True
- ✓ Confirmation displays updated task with completion status
- ✓ Invalid IDs (not found) display helpful error message
- ✓ Non-integer IDs display syntax error
- ✓ Marking already-complete task is allowed (idempotent)

**Example Workflow**:
```
todo> add "Buy milk"
✓ Task added: [1] Buy milk

todo> complete 1
✓ Task marked complete: [1] Buy milk

todo> complete 1
✓ Task marked complete: [1] Buy milk

todo> complete 5
❌ Task not found (ID: 5). Type 'list' to see available tasks.

todo> complete abc
❌ Invalid task ID: abc. Please provide a positive integer.

todo>
```

---

### 4. UPDATE (Change Task Title)

**Purpose**: Change the title of an existing task.

**Syntax**:
```
todo> update <ID> "<NEW_TITLE>"
```

**Input**:
- **ID** (required): Positive integer; must be valid task ID
- **NEW_TITLE** (required): Non-empty string in double quotes; max 500 characters

**Output** (success):
```
✓ Task updated: [<ID>] <NEW_TITLE>
```

**Output** (error):
```
❌ Task not found (ID: <ID>). Type 'list' to see available tasks.
```

or

```
❌ Task title cannot be empty.
```

or

```
❌ Task title exceeds 500 characters.
```

or

```
❌ Invalid syntax. Usage: update <ID> "<NEW_TITLE>"
```

**Acceptance Criteria**:
- ✓ Command updates task's title only (ID and completion status unchanged)
- ✓ Confirmation displays updated task with new title
- ✓ Invalid IDs display not-found error
- ✓ Empty new title is rejected
- ✓ New titles exceeding 500 chars are rejected
- ✓ Quoted title allows spaces and special characters
- ✓ Task completion status is preserved after update

**Example Workflow**:
```
todo> add "Buy milk"
✓ Task added: [1] Buy milk

todo> complete 1
✓ Task marked complete: [1] Buy milk

todo> update 1 "Buy organic milk"
✓ Task updated: [1] Buy organic milk

todo> list
Tasks:
[1] ✓ Buy organic milk

todo> update 5 "Anything"
❌ Task not found (ID: 5). Type 'list' to see available tasks.

todo> update 1 ""
❌ Task title cannot be empty.

todo>
```

---

### 5. DELETE (Remove Task)

**Purpose**: Delete a task from the list.

**Syntax**:
```
todo> delete <ID>
```

**Input**:
- **ID** (required): Positive integer; must be valid task ID

**Output** (success):
```
✓ Task deleted: [<ID>] <TITLE>
```

**Output** (error):
```
❌ Task not found (ID: <ID>). Type 'list' to see available tasks.
```

or

```
❌ Invalid task ID: <ID>. Please provide a positive integer.
```

**Acceptance Criteria**:
- ✓ Command removes task from in-memory TaskList
- ✓ Confirmation displays deleted task (for user awareness)
- ✓ Deleting non-existent task displays friendly error (not a crash)
- ✓ Deleted task no longer appears in 'list' output
- ✓ Non-integer IDs display syntax error

**Example Workflow**:
```
todo> add "Buy milk"
✓ Task added: [1] Buy milk

todo> add "Walk dog"
✓ Task added: [2] Walk dog

todo> delete 1
✓ Task deleted: [1] Buy milk

todo> list
Tasks:
[2]   Walk dog

todo> delete 1
❌ Task not found (ID: 1). Type 'list' to see available tasks.

todo>
```

---

### 6. HELP (Show Commands)

**Purpose**: Display available commands and their syntax.

**Syntax**:
```
todo> help
```

**Input**: None

**Output**:
```
Available commands:
  list              View all tasks
  add "<TITLE>"     Create a new task
  complete <ID>     Mark task as completed
  update <ID> "<TITLE>"  Change task title
  delete <ID>       Delete a task
  help              Show this message
  exit, quit        Exit the application

Type 'todo> ' to enter a command.
```

**Acceptance Criteria**:
- ✓ Command displays all available commands
- ✓ Each command shows syntax and brief description
- ✓ Message is helpful and formatted clearly

---

### 7. EXIT / QUIT (Terminate Application)

**Purpose**: Gracefully exit the application.

**Syntax**:
```
todo> exit
```

or

```
todo> quit
```

**Input**: None

**Output**:
```
Goodbye!
```

**Acceptance Criteria**:
- ✓ Command terminates REPL loop
- ✓ Application exits cleanly
- ✓ Displays farewell message
- ✓ All in-memory data is lost (documented as expected)

---

## Error Messages (Consistent Format)

All error messages follow this pattern:

```
❌ [Error description]. [Hint or recovery suggestion]
```

### Common Errors

| Scenario | Message | Recovery |
|----------|---------|----------|
| Empty command | "Unknown command. Type 'help' for available commands." | User enters valid command |
| Invalid command | "Unknown command: <CMD>. Type 'help' for available commands." | User enters valid command |
| Invalid task ID (not integer) | "Invalid task ID: <ID>. Please provide a positive integer." | User provides integer |
| Task ID not found | "Task not found (ID: <ID>). Type 'list' to see available tasks." | User checks list for valid ID |
| Empty title | "Task title cannot be empty." | User provides non-empty title |
| Title too long | "Task title exceeds 500 characters." | User provides shorter title |
| Missing required argument | "Invalid syntax. Usage: <COMMAND> [ARGS]" | User provides correct arguments |

---

## Edge Cases & Behavior

### Whitespace Handling
- Leading/trailing whitespace in command is trimmed
- Whitespace within quoted title is preserved
- Multiple spaces between command and args are allowed

**Example**:
```
todo>   list
Tasks: ...

todo> add  "Buy  milk  "
✓ Task added: [1] Buy  milk
```

### Case Sensitivity
- Commands are case-insensitive
- Task titles preserve case

**Example**:
```
todo> LIST
Tasks: ...

todo> ADD "Buy MILK"
✓ Task added: [1] Buy MILK
```

### Rapid Commands
- Multiple commands can be entered in succession
- Each command is independent; no state carryover

**Example**:
```
todo> add "Task 1"
✓ Task added: [1] Task 1
todo> add "Task 2"
✓ Task added: [2] Task 2
todo> add "Task 3"
✓ Task added: [3] Task 3
todo> list
Tasks:
[1]   Task 1
[2]   Task 2
[3]   Task 3
```

### Quoted Strings
- Titles must be enclosed in double quotes (`"`)
- Single quotes are treated as literal characters, not string delimiters

**Example**:
```
todo> add "John's birthday party"
✓ Task added: [1] John's birthday party

todo> add 'Buy milk'
❌ Invalid syntax. Usage: add "<TITLE>"
```

---

## Success Criteria Checklist

- ✓ All 5 core operations (list, add, complete, update, delete) are implemented
- ✓ Commands are entered at a prompt (`todo> `)
- ✓ Error messages are clear and actionable
- ✓ Completion status is displayed in task list (✓ or checkmark)
- ✓ Task IDs are unique and sequential
- ✓ Operations provide confirmation messages
- ✓ Help command available and useful
- ✓ Exit command terminates gracefully

