"""
Phase I: CLI Input Parser

This module parses raw command strings into structured command objects.
It validates command syntax and argument counts.
No task data awareness; pure command parsing.
"""

import shlex
from dataclasses import dataclass


@dataclass
class Command:
    """Represents a parsed user command with name and arguments."""

    name: str
    args: list[str]


class InputParser:
    """Parser for CLI commands with syntax validation."""

    VALID_COMMANDS = {"list", "add", "complete", "update", "delete", "help", "exit", "quit"}

    @staticmethod
    def parse(user_input: str) -> tuple[Command | None, str | None]:
        """
        Parse raw user input into a structured command.

        Args:
            user_input: Raw command line input string

        Returns:
            Tuple of (Command or None, error_message or None)
        """
        user_input = user_input.strip()

        if not user_input:
            return None, "No command entered. Type 'help' for available commands."

        try:
            # Use shlex to properly parse quoted arguments
            parts = shlex.split(user_input)
        except ValueError as e:
            return None, f"Invalid syntax: {str(e)}"

        command_name = parts[0].lower()

        if command_name not in InputParser.VALID_COMMANDS:
            return None, f"Unknown command: '{command_name}'. Type 'help' for available commands."

        args = parts[1:]

        # Validate argument counts per command
        error = InputParser._validate_command_args(command_name, args)
        if error:
            return None, error

        return Command(name=command_name, args=args), None

    @staticmethod
    def _validate_command_args(command: str, args: list[str]) -> str | None:
        """
        Validate argument count and types for each command.

        Args:
            command: Command name
            args: List of parsed arguments

        Returns:
            Error message if validation fails, None if valid
        """
        if command == "list":
            if args:
                return "Command 'list' takes no arguments."
        elif command == "add":
            if not args:
                return 'Command "add" requires a task title. Usage: add "<title>"'
            if len(args) > 1:
                return 'Command "add" takes one argument. Usage: add "<title>"'
        elif command == "complete":
            if not args:
                return "Command 'complete' requires a task ID. Usage: complete <ID>"
            if len(args) > 1:
                return "Command 'complete' takes one argument (task ID)."
            # Validate that arg is an integer
            try:
                int(args[0])
            except ValueError:
                return f"Invalid task ID: '{args[0]}'. Please provide a positive integer."
        elif command == "update":
            if len(args) < 2:
                return 'Command "update" requires task ID and new title. Usage: update <ID> "<new title>"'
            if len(args) > 2:
                return 'Command "update" takes two arguments (ID and title).'
            # Validate that first arg is an integer
            try:
                int(args[0])
            except ValueError:
                return f"Invalid task ID: '{args[0]}'. Please provide a positive integer."
        elif command == "delete":
            if not args:
                return "Command 'delete' requires a task ID. Usage: delete <ID>"
            if len(args) > 1:
                return "Command 'delete' takes one argument (task ID)."
            # Validate that arg is an integer
            try:
                int(args[0])
            except ValueError:
                return f"Invalid task ID: '{args[0]}'. Please provide a positive integer."
        elif command in ("help", "exit", "quit"):
            if args:
                return f"Command '{command}' takes no arguments."

        return None
