"""
Phase I: CLI Output Formatter

This module formats task list and messages for console display.
No business logic; pure formatting for readability.
"""

from models.task import Task


class OutputFormatter:
    """Formats output for console display."""

    @staticmethod
    def format_task_list(tasks: list[Task]) -> str:
        """
        Format a list of tasks for console display.

        Args:
            tasks: List of Task objects

        Returns:
            Formatted string for console display
        """
        if not tasks:
            return "No tasks yet. Use 'add' to create one."

        lines = ["Tasks:"]
        for task in tasks:
            lines.append(f"  {task}")

        return "\n".join(lines)

    @staticmethod
    def format_empty_list() -> str:
        """
        Format empty task list message.

        Returns:
            User-friendly empty list message
        """
        return "No tasks yet. Use 'add' to create one."

    @staticmethod
    def format_success(action: str, task: Task | None = None) -> str:
        """
        Format success message for user operations.

        Args:
            action: Description of action performed (e.g., "Task added", "Task marked complete")
            task: Optional Task object to include in message

        Returns:
            Formatted success message
        """
        if task:
            return f"[OK] {action}: {task}"
        return f"[OK] {action}"

    @staticmethod
    def format_error(error_message: str) -> str:
        """
        Format error message for console display.

        Args:
            error_message: Error description

        Returns:
            Formatted error message with consistent prefix
        """
        return f"[ERROR] {error_message}"

    @staticmethod
    def format_help() -> str:
        """
        Format help/command reference message.

        Returns:
            Formatted help text showing all available commands
        """
        return """Available commands:
  list                    View all tasks
  add "<title>"           Create a new task
  complete <ID>           Mark task as completed
  update <ID> "<title>"   Change task title
  delete <ID>             Delete a task
  help                    Show this message
  exit, quit              Exit the application

Examples:
  todo> add "Buy groceries"
  todo> list
  todo> complete 1
  todo> update 1 "Buy groceries and cook dinner"
  todo> delete 1

Type 'todo> ' to enter a command."""

    @staticmethod
    def format_exit() -> str:
        """
        Format exit message.

        Returns:
            Formatted exit message
        """
        return "[OK] Goodbye!"
