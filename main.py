import data.version
import data.commands as commands


def main():
    while True:
        try:
            user_input = input(
                f"Python Project Manager {data.version.app_version}: "
            ).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Python Project Manager...")
            break

        if not user_input:
            continue

        if user_input.startswith("/"):
            category = "config_commands"
            command_name = user_input[1:].strip()
        elif user_input.startswith("!"):
            category = "extension_commands"
            command_name = user_input[1:].strip()
        else:
            category = "normal_commands"
            command_name = user_input

        command = commands.commands_list[category].get(command_name)

        if callable(command):
            try:
                command()
            except Exception as error:
                print(f"Command error: {error}")
        else:
            print(f"Command not found: {command_name}")


if __name__ == "__main__":
    main()
