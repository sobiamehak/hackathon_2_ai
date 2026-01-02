from src.services.todo_manager import TodoManager
from src.cli.cli_interface import CLIInterface


def main():
    """
    Instantiate TodoManager and run CLI loop.
    """
    print("Welcome to the Todo Application!")

    # Create the TodoManager instance
    todo_manager = TodoManager()

    # Create the CLI interface
    cli = CLIInterface(todo_manager)

    # Run the main application loop
    running = True
    while running:
        try:
            cli.display_menu()
            running = cli.handle_user_input()
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Exiting gracefully...")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Continuing application...")


if __name__ == "__main__":
    main()