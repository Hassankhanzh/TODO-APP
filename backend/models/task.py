"""
Phase I: In-Memory Task Model and TaskList Manager

This module provides the core domain model for the Todo application.
All task data is stored in-memory using Python data structures only.
No persistence layer is used in Phase I.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item with unique ID, title, and completion status."""

    id: int
    title: str
    is_completed: bool = False

    def __str__(self) -> str:
        """Format task for console display."""
        status_indicator = "[DONE]" if self.is_completed else "[ ]  "
        return f"[{self.id}] {status_indicator} {self.title}"


class TaskList:
    """In-memory collection that manages all Task instances with CRUD operations."""

    def __init__(self):
        """Initialize empty task list with auto-incrementing ID counter."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def create_task(self, title: str) -> Task:
        """
        Create a new task with the given title.

        Args:
            title: Non-empty string (max 500 chars)

        Returns:
            Task: New task with auto-assigned ID, is_completed=False

        Raises:
            ValueError: If title is empty or exceeds 500 chars
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")

        if len(title) > 500:
            raise ValueError("Task title exceeds 500 characters.")

        task = Task(id=self.next_id, title=title, is_completed=False)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks in creation order.

        Returns:
            list[Task]: Tasks ordered by creation sequence (earliest first)
                        Returns empty list if no tasks exist
        """
        return list(self.tasks.values())

    def get_task(self, task_id: int) -> Task | None:
        """
        Retrieve a specific task by ID.

        Args:
            task_id: Integer task ID

        Returns:
            Task: Task with matching ID, or None if not found
        """
        return self.tasks.get(task_id)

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
        """
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty.")

        if len(new_title) > 500:
            raise ValueError("Task title exceeds 500 characters.")

        task = self.tasks[task_id]  # Raises KeyError if not found
        task.title = new_title
        return task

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
        """
        task = self.tasks[task_id]  # Raises KeyError if not found
        task.is_completed = completed
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: Integer task ID

        Returns:
            bool: True if task was deleted, False if task_id not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
