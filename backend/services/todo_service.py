"""
Phase I: Todo Service Layer

This module provides high-level business logic operations for todo management.
It wraps the TaskList manager and handles validation and error semantics.
No I/O or CLI awareness; pure business logic.
"""

from models.task import Task, TaskList


class TodoService:
    """High-level service for todo operations with validation and error handling."""

    def __init__(self):
        """Initialize service with a new TaskList manager."""
        self.task_list = TaskList()

    def create_task(self, title: str) -> tuple[Task | None, str | None]:
        """
        Create a new task with validation.

        Args:
            title: Task title string

        Returns:
            Tuple of (Task or None, error_message or None)
        """
        try:
            task = self.task_list.create_task(title)
            return task, None
        except ValueError as e:
            return None, str(e)

    def get_all_tasks(self) -> tuple[list[Task], str | None]:
        """
        Retrieve all tasks.

        Returns:
            Tuple of (task list, error_message or None)
        """
        try:
            tasks = self.task_list.get_all_tasks()
            return tasks, None
        except Exception as e:
            return [], f"Error retrieving tasks: {str(e)}"

    def get_task(self, task_id: int) -> tuple[Task | None, str | None]:
        """
        Retrieve a specific task by ID.

        Args:
            task_id: Integer task ID

        Returns:
            Tuple of (Task or None, error_message or None)
        """
        try:
            task = self.task_list.get_task(task_id)
            if task is None:
                return None, f"Task not found (ID: {task_id}). Type 'list' to see available tasks."
            return task, None
        except Exception as e:
            return None, f"Error retrieving task: {str(e)}"

    def update_task(self, task_id: int, new_title: str) -> tuple[Task | None, str | None]:
        """
        Update a task's title with validation.

        Args:
            task_id: Integer task ID
            new_title: New task title string

        Returns:
            Tuple of (updated Task or None, error_message or None)
        """
        try:
            task = self.task_list.update_task(task_id, new_title)
            return task, None
        except KeyError:
            return None, f"Task not found (ID: {task_id}). Type 'list' to see available tasks."
        except ValueError as e:
            return None, str(e)
        except Exception as e:
            return None, f"Error updating task: {str(e)}"

    def mark_task_complete(self, task_id: int, completed: bool) -> tuple[Task | None, str | None]:
        """
        Mark a task as completed or incomplete.

        Args:
            task_id: Integer task ID
            completed: Boolean completion status

        Returns:
            Tuple of (updated Task or None, error_message or None)
        """
        try:
            task = self.task_list.mark_complete(task_id, completed)
            return task, None
        except KeyError:
            return None, f"Task not found (ID: {task_id}). Type 'list' to see available tasks."
        except Exception as e:
            return None, f"Error marking task: {str(e)}"

    def delete_task(self, task_id: int) -> tuple[Task | None, str | None]:
        """
        Delete a task by ID.

        Args:
            task_id: Integer task ID

        Returns:
            Tuple of (deleted Task or None, error_message or None)
        """
        try:
            task = self.task_list.get_task(task_id)
            if task is None:
                return None, f"Task not found (ID: {task_id}). Type 'list' to see available tasks."

            if self.task_list.delete_task(task_id):
                return task, None
            else:
                return None, f"Error deleting task (ID: {task_id})."
        except Exception as e:
            return None, f"Error deleting task: {str(e)}"
