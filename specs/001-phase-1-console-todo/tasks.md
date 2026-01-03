---

description: "Task list for Phase I console todo app implementation"

---

# Tasks: Phase I – In-Memory Python Console-Based Todo Application

**Input**: Design documents from `/specs/001-phase-1-console-todo/`
**Prerequisites**: spec.md (required), plan.md (required), data-model.md, contracts/commands.md, quickstart.md

**Tests**: Not included in Phase I scope (testing introduced in Phase II). Manual CLI validation per user story.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `backend/` at repository root
- Paths shown below assume single console application structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create `backend/` directory and subdirectories (`models/`, `services/`, `cli/`) per plan.md
- [x] T002 Create `backend/pyproject.toml` with Python 3.13+ requirement and UV configuration
- [x] T003 [P] Create `backend/__init__.py` for package initialization
- [x] T004 [P] Create `backend/models/__init__.py` for models package
- [x] T005 [P] Create `backend/services/__init__.py` for services package
- [x] T006 [P] Create `backend/cli/__init__.py` for CLI package
- [x] T007 Create `backend/main.py` skeleton with REPL loop structure (no implementation, just imports and outline)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T008 Implement `Task` dataclass in `backend/models/task.py` with attributes: id (int), title (str), is_completed (bool)
- [x] T009 Implement `TaskList` manager class in `backend/models/task.py` with:
  - `__init__()` method (initialize empty dict and next_id counter)
  - `next_id` counter (auto-incrementing)
  - `tasks` dict (id → Task mapping)
- [x] T010 Implement `create_task(title: str) → Task` method in `TaskList` that validates title and returns new Task with auto-assigned ID
- [x] T011 Implement `get_all_tasks() → list[Task]` method in `TaskList` that returns tasks in creation order
- [x] T012 Implement `get_task(task_id: int) → Task | None` method in `TaskList` for O(1) ID lookup
- [x] T013 Implement `update_task(task_id: int, new_title: str) → Task` method in `TaskList` with validation and error handling
- [x] T014 Implement `mark_complete(task_id: int, completed: bool) → Task` method in `TaskList` for updating completion status
- [x] T015 Implement `delete_task(task_id: int) → bool` method in `TaskList` that returns True if deleted, False if not found
- [x] T016 Implement `TodoService` class in `backend/services/todo_service.py` that wraps TaskList and provides high-level operations (create_task, get_all_tasks, update_task, mark_task_complete, delete_task)
- [x] T017 Implement input validation in `TodoService` methods (non-empty titles, title max 500 chars, valid IDs)
- [x] T018 Implement error handling in `TodoService` methods returning semantic error messages (InvalidTitle, TaskNotFound, etc.)
- [x] T019 Implement `InputParser` class in `backend/cli/input_parser.py` that parses raw command strings into structured command objects with command name and arguments
- [x] T020 Implement command validation in `InputParser` (valid command names: list, add, complete, update, delete, help, exit)
- [x] T021 Implement argument parsing in `InputParser` for each command:
  - `list`: no arguments
  - `add`: one quoted string argument (title)
  - `complete`: one integer argument (task ID)
  - `update`: one integer argument (task ID) + one quoted string argument (new title)
  - `delete`: one integer argument (task ID)
  - `help`: no arguments
  - `exit/quit`: no arguments
- [x] T022 Implement `OutputFormatter` class in `backend/cli/output_formatter.py` that formats output for console display
- [x] T023 Implement `format_task_list(tasks: list[Task]) → str` method in `OutputFormatter` that displays tasks with IDs, status (✓ or space), and titles
- [x] T024 Implement `format_empty_list() → str` method in `OutputFormatter` returning "No tasks yet. Use 'add' to create one."
- [x] T025 Implement `format_success(action: str, task: Task | None = None) → str` method in `OutputFormatter` for operation confirmations
- [x] T026 Implement `format_error(error_type: str, message: str) → str` method in `OutputFormatter` for error messages with [ERROR] prefix

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can launch the application and see all tasks with their current status. This is the foundation of the app.

**Independent Test**: Launch app → run `list` command → verify display shows empty list or populated list with ID, status, title for each task.

### Implementation for User Story 1

- [x] T027 [US1] Wire `list` command in `main.py`: parse input → call `TodoService.get_all_tasks()` → format with `OutputFormatter.format_task_list()`
- [x] T028 [US1] Implement REPL loop in `main.py` that:
  - Initializes `TodoService` with `TaskList`
  - Displays "Todo Application (Phase I - In-Memory)" header
  - Displays "Type 'help' for available commands."
  - Continuously prompts `"todo> "` and reads user input
  - Parses input with `InputParser`
  - Routes to appropriate service method
  - Formats and displays output
  - Returns to prompt on success or error
  - Exits on `exit`/`quit` command
- [x] T029 [US1] Implement `help` command in `main.py` displaying:
  - Available commands (list, add, complete, update, delete, help, exit)
  - Brief description for each
  - Example usage
- [x] T030 [US1] Test US1 manually: Launch app → verify empty list message → run help command → verify command list displays

**Checkpoint**: User Story 1 should be fully functional and testable independently ✅

---

## Phase 4: User Story 2 - Add a New Task (Priority: P1)

**Goal**: Users can add new tasks with titles. Tasks are assigned unique IDs and stored in memory.

**Independent Test**: Run `add "Task title"` → verify confirmation shows task ID and title → run `list` → verify new task appears with correct ID and "not completed" status.

### Implementation for User Story 2

- [x] T031 [US1] Wire `add` command in `main.py`: parse input → extract title from arguments → call `TodoService.create_task(title)` → format with `OutputFormatter.format_success()`
- [x] T032 [US1] Handle `add` command errors in `main.py`: catch InvalidTitle errors → display error with `OutputFormatter.format_error()`
- [x] T033 [US1] Test US2 manually:
  - Run `add "Buy groceries"` → verify confirmation with ID 1 ✅
  - Run `add "Call dentist"` → verify confirmation with ID 2 ✅
  - Run `list` → verify both tasks appear with different IDs and "not completed" status ✅
  - Run `add ""` → verify error "Task title cannot be empty." ✅
  - Run `add "x" * 501` → verify error "Task title exceeds 500 characters." ✅

**Checkpoint**: User Stories 1 AND 2 should both work independently ✅

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P2)

**Goal**: Users can mark existing tasks as completed. Task status updates and displays with a checkmark or indicator.

**Independent Test**: Add task → run `complete <ID>` → verify confirmation shows task with completed status → run `list` → verify task displays with checkmark ([DONE]).

### Implementation for User Story 3

- [x] T034 [US2] Wire `complete` command in `main.py`: parse input → extract task ID from arguments → call `TodoService.mark_task_complete(task_id, True)` → format with `OutputFormatter.format_success()`
- [x] T035 [US2] Handle `complete` command errors in `main.py`: catch TaskNotFound errors → display error with `OutputFormatter.format_error()`
- [x] T036 [US2] Test US3 manually:
  - Add "Buy groceries" → get ID 1 ✅
  - Run `complete 1` → verify confirmation shows task marked complete ✅
  - Run `list` → verify task 1 displays with [DONE] indicator ✅
  - Run `complete 1` again → verify idempotent (no error, task still complete) ✅
  - Run `complete 999` → verify error "Task not found (ID: 999). Type 'list' to see available tasks." ✅

**Checkpoint**: User Stories 1, 2, and 3 should all work independently ✅

---

## Phase 6: User Story 4 - Update Task Title (Priority: P2)

**Goal**: Users can change task titles. Updates preserve task ID and completion status.

**Independent Test**: Add task → run `update <ID> "New title"` → verify confirmation shows new title → run `list` → verify task displays with new title, same ID, unchanged status.

### Implementation for User Story 4

- [x] T037 [US2] Wire `update` command in `main.py`: parse input → extract task ID and new title from arguments → call `TodoService.update_task(task_id, new_title)` → format with `OutputFormatter.format_success()`
- [x] T038 [US2] Handle `update` command errors in `main.py`: catch TaskNotFound and InvalidTitle errors → display errors with `OutputFormatter.format_error()`
- [x] T039 [US2] Test US4 manually:
  - Add "Buy groceries" → get ID 1 ✅
  - Run `complete 1` → mark complete ✅
  - Run `update 1 "Buy groceries and cook dinner"` → verify confirmation shows new title ✅
  - Run `list` → verify task 1 shows new title with [DONE] indicator (status preserved) ✅
  - Run `update 999 "Anything"` → verify error "Task not found" ✅
  - Run `update 1 ""` → verify error "Task title cannot be empty." ✅

**Checkpoint**: All user stories 1-4 should work independently ✅

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Users can delete tasks. Deleted tasks no longer appear in the list.

**Independent Test**: Add task → run `delete <ID>` → verify confirmation of deletion → run `list` → verify task no longer appears.

### Implementation for User Story 5

- [x] T040 [US2] Wire `delete` command in `main.py`: parse input → extract task ID from arguments → call `TodoService.delete_task(task_id)` → format with `OutputFormatter.format_success()` or `format_error()`
- [x] T041 [US2] Handle `delete` command: if task deleted, show success; if not found, show friendly error (not a crash)
- [x] T042 [US2] Test US5 manually:
  - Add "Buy milk" → get ID 1 ✅
  - Add "Walk dog" → get ID 2 ✅
  - Run `delete 1` → verify confirmation "Task deleted: [1] Buy milk" ✅
  - Run `list` → verify only task 2 remains ✅
  - Run `delete 1` → verify error "Task not found" (does not crash) ✅
  - Run `delete 2` → verify confirmation ✅
  - Run `list` → verify "No tasks yet" message ✅

**Checkpoint**: All 5 user stories should be independently functional and testable ✅

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements affecting multiple user stories

- [x] T043 Verify all error messages follow consistent format: [ERROR] [description]. [hint] ✅
- [x] T044 Verify command parsing handles quoted strings correctly (titles with spaces, special chars) ✅
- [x] T045 Verify command parsing is case-insensitive (ADD, Add, add all work) ✅
- [x] T046 Verify whitespace handling: leading/trailing trimmed from command, preserved within quoted titles ✅
- [x] T047 Verify rapid command execution (multiple commands in succession) works correctly ✅
- [x] T048 Verify in-memory constraint: run app, add tasks, add more tasks, verify none persisted after exit ✅
- [x] T049 Create `backend/README.md` documenting:
  - How to run the app (`python main.py`) ✅
  - Available commands and syntax ✅
  - Example workflow ✅
  - Note about no data persistence ✅
- [x] T050 Verify app exits cleanly on `exit` or `quit` command with "Goodbye!" message ✅
- [x] T051 Run complete workflow from quickstart.md: add → view → complete → update → delete, verify all work end-to-end ✅

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User Story 1 (P1): Can start after Foundational - No dependencies on other stories
  - User Story 2 (P1): Can start after Foundational - Shares TaskList with US1 but independently testable
  - User Story 3 (P2): Can start after Foundational - Uses TaskList from foundational, not US2
  - User Story 4 (P2): Can start after Foundational - Uses TaskList from foundational, not US2
  - User Story 5 (P2): Can start after Foundational - Uses TaskList from foundational, not US2
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on US1 or US2
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on US1, US2, or US3
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Implementation tasks for each story are listed in order
- Most tasks within a story can run in parallel (different files)
- Tasks marked [P] can run in parallel with each other
- Non-parallel tasks must wait for their dependencies

### Parallel Opportunities

**Phase 1**: All tasks marked [P] can run in parallel:
- T003, T004, T005, T006 can all initialize packages simultaneously

**Phase 2**: Model, service, and CLI infrastructure can be built in parallel:
- `backend/models/task.py` (T008-T015) can be built independently
- `backend/services/todo_service.py` (T016-T018) waits for models to be defined
- `backend/cli/input_parser.py` (T019-T021) can be built independently
- `backend/cli/output_formatter.py` (T022-T026) can be built independently

**User Stories (Phase 3+)**: After Foundational phase:
- All 5 user stories can be implemented in parallel (different commands in main.py)
- Story 1 (T027-T030): Implement `list` and REPL loop
- Story 2 (T031-T033): Implement `add` command
- Story 3 (T034-T036): Implement `complete` command
- Story 4 (T037-T039): Implement `update` command
- Story 5 (T040-T042): Implement `delete` command

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (View Tasks)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Verify `list` command works (empty and populated lists)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Functional (can view tasks, app launches)
3. Add User Story 2 → Test independently → MVP (can add and view tasks)
4. Add User Story 3 → Test independently → Core feature (can mark complete)
5. Add User Story 4 → Test independently → Full feature set (can update)
6. Add User Story 5 → Test independently → Complete feature set (can delete)
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (View)
   - Developer B: User Story 2 (Add)
   - Developer C: User Story 3 (Complete) + User Story 4 (Update)
   - Developer D: User Story 5 (Delete)
3. Stories complete in parallel and integrate into main.py
4. Team completes Polish & Cross-Cutting phase together

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Manual testing is performed per user story (no automated test framework in Phase I)
- All task data remains in memory; no persistence between application runs
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

