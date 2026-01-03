# Data Model: Phase I – In-Memory Python Console-Based Todo Application

**Date**: 2026-01-03
**Version**: 1.0
**Scope**: Phase I in-memory application; no persistence, no external storage

## Task Entity

### Definition
A Task represents a single todo item with a unique identifier, descriptive title, and completion status.

### Attributes

| Attribute | Type | Constraints | Description |
|-----------|------|-----------|-------------|
| `id` | `int` | ≥ 1, unique, auto-assigned | Unique identifier assigned at creation; incrementing counter |
| `title` | `str` | Non-empty, ≤ 500 chars | Human-readable task description; user-provided at creation |
| `is_completed` | `bool` | Default: `False` | Completion status; mutable via "complete" or "update" operations |

### Status Lifecycle

```
Creation:
  Task(id=1, title="Buy groceries", is_completed=False)

Operations:
  - complete(id=1) → is_completed = True
  - update(id=1, new_title="Buy groceries and cook") → title = "Buy groceries and cook"
  - delete(id=1) → Task removed from TaskList

Final State (before deletion):
  Task(id=1, title="Buy groceries", is_completed=True)
```

### Representation Examples

```python
# Python dataclass representation
@dataclass
class Task:
    id: int
    title: str
    is_completed: bool = False

# Example instances
task_1 = Task(id=1, title="Buy groceries", is_completed=False)
task_2 = Task(id=2, title="Call dentist", is_completed=True)

# String representation for console output
# Format: "[{id}] {'✓' if completed else ' '} {title}"
# Example: "[1]   Buy groceries"
# Example: "[2] ✓ Call dentist"
```

## TaskList Manager

### Definition
TaskList is an in-memory collection that manages all Task instances, providing CRUD operations and maintaining task order by creation sequence.

### Internal Data Structure

```python
class TaskList:
    def __init__(self):
        self.tasks: dict[int, Task] = {}      # id → Task mapping for O(1) lookup
        self.next_id: int = 1                  # Auto-incrementing counter for new task IDs
```

**Design Rationale**:
- Using `dict[int, Task]` ensures O(1) lookup by ID and easy mutation
- Insertion order is preserved in Python 3.7+ (dict is ordered)
- `next_id` counter eliminates gaps and ensures sequential IDs

### Core Operations

#### 1. Create Task
```python
def create_task(self, title: str) -> Task:
    """
    Create a new task with the given title.

    Args:
        title: Non-empty string (max 500 chars)

    Returns:
        Task: New task with auto-assigned ID, is_completed=False

    Raises:
        ValueError: If title is empty or exceeds 500 chars

    Example:
        >>> task = task_list.create_task("Buy milk")
        >>> task.id
        1
        >>> task.is_completed
        False
    """
```

#### 2. Get All Tasks
```python
def get_all_tasks(self) -> list[Task]:
    """
    Retrieve all tasks in creation order.

    Returns:
        list[Task]: Tasks ordered by creation sequence (earliest first)
                    Returns empty list if no tasks exist

    Example:
        >>> tasks = task_list.get_all_tasks()
        >>> len(tasks)
        3
        >>> [t.title for t in tasks]
        ['Buy groceries', 'Call dentist', 'Book appointment']
    """
```

#### 3. Get Task by ID
```python
def get_task(self, task_id: int) -> Task | None:
    """
    Retrieve a specific task by ID.

    Args:
        task_id: Integer task ID

    Returns:
        Task: Task with matching ID, or None if not found

    Example:
        >>> task = task_list.get_task(1)
        >>> task.title if task else "Not found"
        'Buy groceries'
    """
```

#### 4. Update Task Title
```python
def update_task(self, task_id: int, new_title: str) -> Task:
    """
    Update a task's title.

    Args:
        task_id: Integer task ID
        new_title: Non-empty string (max 500 chars)

    Returns:
        Task: Updated task

    Raises:
        ValueError: If new_title is empty or exceeds 500 chars
        KeyError: If task_id does not exist

    Example:
        >>> task = task_list.update_task(1, "Buy groceries and milk")
        >>> task.title
        'Buy groceries and milk'
    """
```

#### 5. Mark Task Complete/Incomplete
```python
def mark_complete(self, task_id: int, completed: bool) -> Task:
    """
    Mark a task as completed or incomplete.

    Args:
        task_id: Integer task ID
        completed: Boolean; True to mark complete, False to mark incomplete

    Returns:
        Task: Updated task

    Raises:
        KeyError: If task_id does not exist

    Example:
        >>> task = task_list.mark_complete(1, True)
        >>> task.is_completed
        True
    """
```

#### 6. Delete Task
```python
def delete_task(self, task_id: int) -> bool:
    """
    Delete a task by ID.

    Args:
        task_id: Integer task ID

    Returns:
        bool: True if task was deleted, False if task_id not found

    Example:
        >>> deleted = task_list.delete_task(1)
        >>> deleted
        True
        >>> task_list.get_task(1)
        None
    """
```

## Validation Rules

### Task Title Validation
- **Not empty**: Title must contain at least one non-whitespace character
- **Max length**: Title should not exceed 500 characters
- **Allowed characters**: Any printable Unicode characters (no restriction on symbols, numbers, special chars)
- **Whitespace handling**: Leading/trailing whitespace is allowed but should be preserved as-is

### Task ID Validation
- **Unique**: Every task ID is unique
- **Incrementing**: IDs are assigned sequentially (1, 2, 3, ...)
- **Immutable**: Task ID cannot be changed after creation
- **Valid range**: IDs are positive integers ≥ 1

### Operation State Validation
- **Idempotent completion**: Marking a task complete twice is allowed; second call is no-op
- **Update non-existent task**: Raises error; operation fails atomically
- **Delete non-existent task**: Returns False; does not raise error (safe operation)

## Error Handling

### Error Types

| Error | Condition | Message | Recovery |
|-------|-----------|---------|----------|
| InvalidTitle | Empty or whitespace-only title | "Task title cannot be empty" | User retries with non-empty title |
| TitleTooLong | Title exceeds 500 chars | "Task title exceeds 500 characters" | User provides shorter title |
| TaskNotFound | Task ID does not exist | "Task not found (ID: {id})" | User checks task list for valid IDs |
| InvalidID | ID is not a positive integer | "Invalid task ID: {id}" | User provides valid integer ID |

### Error Propagation

```python
# Service layer (todo_service.py) catches and translates errors:
try:
    task = task_list.create_task(user_input_title)
except ValueError as e:
    return {"error": str(e), "task": None}

# CLI layer (main.py) formats and displays:
result = service.create_task(title)
if result["error"]:
    print(f"❌ {result['error']}")
else:
    print(f"✓ Task added: {result['task']}")
```

## In-Memory Storage Guarantees

### Atomicity
- All operations are atomic within a single function call
- Either operation completes fully or fails with no partial updates

### Consistency
- TaskList maintains invariant: all task IDs are unique and sequential
- Task state is always consistent (no partially-created or corrupted tasks)

### Isolation
- Single-threaded application; no concurrent access issues (Phase I)
- Each operation is isolated and independent

### Durability
- **NOT APPLICABLE**: Phase I has no persistence
- **Data Loss**: All data is lost when application terminates
- **This is documented and intentional** for Phase I scope

## Example: Complete Task Lifecycle

```python
# Initialize TaskList
task_list = TaskList()

# Step 1: Create task
task_1 = task_list.create_task("Buy groceries")
assert task_1.id == 1
assert task_1.title == "Buy groceries"
assert task_1.is_completed == False

# Step 2: Create another task
task_2 = task_list.create_task("Call dentist")
assert task_2.id == 2

# Step 3: View all tasks
all_tasks = task_list.get_all_tasks()
assert len(all_tasks) == 2

# Step 4: Mark first task complete
task_1_updated = task_list.mark_complete(1, True)
assert task_1_updated.is_completed == True

# Step 5: Update task title
task_1_updated = task_list.update_task(1, "Buy groceries and cook dinner")
assert task_1_updated.title == "Buy groceries and cook dinner"

# Step 6: Delete task
deleted = task_list.delete_task(1)
assert deleted == True

# Step 7: Verify deletion
all_tasks = task_list.get_all_tasks()
assert len(all_tasks) == 1
assert all_tasks[0].id == 2
```

## Design Principles

1. **Immutable After Creation**: Task IDs and creation order are immutable
2. **Explicit Validation**: All inputs validated at model boundary
3. **Semantic Errors**: Error messages explain what went wrong and why
4. **Deterministic**: Operations produce consistent, predictable results
5. **No Side Effects**: Operations don't modify external state (in-memory only)

