from time import perf_counter

from .audio.recorder import record_audio
from .asr.whisper_engine import WhisperEngine
from .nlu.intent_recognizer import recognize_intent
from .commands.validator import validate_command


def main():
    print("=" * 50)
    print("Qazaq Voice - Voice Command PoC")
    print("DRY RUN: Windows actions are disabled")
    print("=" * 50)

    engine = WhisperEngine(
        model_size="small",
        device="cpu",
        compute_type="int8"
    )

    while True:
        command = input(
            "\nPress Enter to record or type 'exit': "
        )

        if command.strip().casefold() == "exit":
            break

        try:
            audio, sample_rate = record_audio(duration=5)

            start = perf_counter()

            text = engine.transcribe(audio, sample_rate)

            intent, params = recognize_intent(text)
            approved = validate_command(intent, params)

            latency = perf_counter() - start

            print(f"Recognized text: {text}")
            print(f"Intent: {intent}")
            print(f"Parameters: {params}")
            print(f"Latency: {latency:.3f}s")

            if approved:
                print("Status: APPROVED (dry run)")
            else:
                print("Status: REJECTED")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()