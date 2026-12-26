"""MTR live CLI: explicit text/voice input, allowlisted real execution."""
import argparse

from .command_service import CommandService


STAGES = {
    "loading_model": "Whisper моделі жүктелуде...",
    "recording": "Қазір сөйлеңіз (5 секунд).",
    "recognizing": "Сөйлеу танылуда...",
    "validating": "Команда тексерілуде...",
    "executing": "Команда орындалуда...",
}


def show_stage(stage):
    print(STAGES.get(stage, stage), flush=True)


def show_result(result):
    print(f"Transcript: {result.transcript or '—'}")
    print(f"Intent: {result.intent}")
    print(f"Parameters: {result.params}")
    print(f"Status: {result.status.upper()}")
    print(f"Feedback: {result.message}")
    if result.latency_seconds is not None:
        print(f"Latency (post-capture for voice): {result.latency_seconds:.3f}s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="small", choices=("small", "medium"))
    args = parser.parse_args()
    service = CommandService(model_size=args.model)
    print("Qazaq Voice | MTR live prototype")
    print("LIVE: validated commands perform real actions.")
    print("Enter = 5-second microphone capture; text = typed fallback; exit = quit.")
    while True:
        try:
            raw = input("\nКоманда: ").strip()
            if raw.casefold() == "exit":
                break
            result = (
                service.run_voice(on_stage=show_stage)
                if not raw
                else service.run_text(raw, on_stage=show_stage)
            )
            show_result(result)
        except (EOFError, KeyboardInterrupt):
            print("\nСау болыңыз!")
            break


if __name__ == "__main__":
    main()
