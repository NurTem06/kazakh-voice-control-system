
from .commands.registry import execute_command
from .commands.validator import validate_command
from .nlu.intent_recognizer import recognize_intent


def main():
    print("=" * 40)
    print("Qazaq Voice v0.2")
    print("Шығу үшін 'exit' енгізіңіз.")
    print("=" * 40)

    while True:

        raw_command = input(
            "\nКоманданы енгізіңіз: "
        ).strip()

        if raw_command.casefold() == "exit":
            print("Сау болыңыз!")
            break

        intent, params = recognize_intent(raw_command)

        print(f"Intent: {intent}")
        print(f"Parameters: {params}")

        if not validate_command(intent, params):
            print(
                "Белгісіз немесе рұқсат етілмеген команда."
            )
            continue

        try:
            result = execute_command(intent, **params)

            print(f"Result: {result}")

        except Exception as error:
            print(f"Қате: {error}")


if __name__ == "__main__":
    main()
