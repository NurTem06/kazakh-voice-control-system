
from .commands.registry import execute_command
from .commands.validator import validate_command


TEXT_COMMANDS = {
    "калькуляторды аш": "open_calculator",
    "браузерді аш": "open_browser",
    "блокнотты аш": "open_notepad",
    "дыбысты көтер": "volume_up",
    "дыбысты азайт": "volume_down",
    "уақытты көрсет": "show_time",
}


def main():
    print("=" * 40)
    print("Qazaq Voice v0.1")
    print("Шығу үшін 'exit' енгізіңіз.")
    print("=" * 40)

    while True:
        raw_command = input("\nКоманданы енгізіңіз: ").strip()
        command = raw_command.lower()

        if command == "exit":
            print("Сау болыңыз!")
            break

        params = {}

        if command.startswith("google-дан ") and command.endswith(" ізде"):
            intent = "web_search"

            query = raw_command[len("google-дан "):-len(" ізде")]
            params = {"query": query.strip()}

        else:
            intent = TEXT_COMMANDS.get(command, "UNKNOWN")

        if not validate_command(intent, params):
            print("Белгісіз немесе рұқсат етілмеген команда.")
            continue

        try:
            result = execute_command(intent, **params)

            print(f"Intent: {intent}")
            print(f"Result: {result}")

        except Exception as error:
            print(f"Қате: {error}")


if __name__ == "__main__":
    main()
