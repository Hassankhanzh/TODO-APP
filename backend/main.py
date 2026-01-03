"""
Phase I: In-Memory Python Console-Based Todo Application

This is the main entry point for the Phase I Todo application.
It provides a REPL (Read-Eval-Print Loop) for interactive command-line interaction.
All todo data is stored strictly in memory using Python data structures.
No persistence, files, or external databases are used.

Usage:
    python main.py

Commands:
    list                    View all tasks
    add "<title>"           Create a new task
    complete <ID>           Mark task as completed
    update <ID> "<title>"   Change task title
    delete <ID>             Delete a task
    help                    Show available commands
    exit, quit              Exit the application
"""

try:
    # Try absolute imports first (when running as module)
    from services.todo_service import TodoService
    from cli.input_parser import InputParser
    from cli.output_formatter import OutputFormatter
except ImportError:
    # Fall back to relative imports (when running as script)
    from .services.todo_service import TodoService
    from .cli.input_parser import InputParser
    from .cli.output_formatter import OutputFormatter


def main():
    """
    Main REPL loop for the Todo application.

    Initializes the service layer and enters an interactive command loop.
    Commands are parsed, executed, and results are formatted for display.
    """
    # Initialize service with in-memory TaskList
    service = TodoService()
    formatter = OutputFormatter()

    # Display header
    print("Todo Application (Phase I - In-Memory)")
    print("Type 'help' for available commands.\n")

    # REPL loop
    while True:
        try:
            # Prompt user for input
            user_input = input("todo> ").strip()

            # Handle empty input
            if not user_input:
                continue

            # Parse command
            command, parse_error = InputParser.parse(user_input)
            if parse_error:
                print(formatter.format_error(parse_error))
                continue

            # Route to appropriate handler
            if command.name == "list":
                tasks, error = service.get_all_tasks()
                if error:
                    print(formatter.format_error(error))
                else:
                    print(formatter.format_task_list(tasks))

            elif command.name == "add":
                title = command.args[0]
                task, error = service.create_task(title)
                if error:
                    print(formatter.format_error(error))
                else:
                    print(formatter.format_success("Task added", task))

            elif command.name == "complete":
                task_id = int(command.args[0])
                task, error = service.mark_task_complete(task_id, True)
                if error:
                    print(formatter.format_error(error))
                else:
                    print(formatter.format_success("Task marked complete", task))

            elif command.name == "update":
                task_id = int(command.args[0])
                new_title = command.args[1]
                task, error = service.update_task(task_id, new_title)
                if error:
                    print(formatter.format_error(error))
                else:
                    print(formatter.format_success("Task updated", task))

            elif command.name == "delete":
                task_id = int(command.args[0])
                task, error = service.delete_task(task_id)
                if error:
                    print(formatter.format_error(error))
                else:
                    print(formatter.format_success("Task deleted", task))

            elif command.name == "help":
                print(formatter.format_help())

            elif command.name in ("exit", "quit"):
                print(formatter.format_exit())
                break

        except EOFError:
            # Handle end of input (Ctrl+D or piped input exhausted)
            print("\n" + formatter.format_exit())
            break
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n" + formatter.format_exit())
            break
        except Exception as e:
            # Catch any unexpected errors
            print(formatter.format_error(f"Unexpected error: {str(e)}"))


if __name__ == "__main__":
    main()
