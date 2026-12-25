
from time import perf_counter

from ..audio.recorder import record_audio
from .whisper_engine import WhisperEngine

def main():

    print("=" * 45)
    print("Qazaq Voice - Neural ASR Demo")
    print("=" * 45)

    try:

        engine = WhisperEngine(
            model_size="small",
            device="cpu",
            compute_type="int8"
        )

    except Exception as error:
        print(f"Model loading error: {error}")
        return

    while True:

        command = input(
            "\nPress Enter to record or type 'exit': "
        )

        if command.strip().casefold() == "exit":
            break

        try:

            audio, sample_rate = record_audio(
                duration=5
            )

            start = perf_counter()

            text = engine.transcribe(
                audio,
                sample_rate
            )

            latency = perf_counter() - start

            if not text:
                print("No speech detected.")
                continue

            print("\nRecognition result:")
            print(f"Text: {text}")
            print(f"ASR latency: {latency:.3f}s")

        except Exception as error:
            print(f"ASR error: {error}")

if __name__ == "__main__":
    main()