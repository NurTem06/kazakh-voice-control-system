
from .recorder import record_audio
from .preprocessing import (
    preprocess_audio,
    calculate_rms,
    calculate_peak,
    is_silent
)
from .wav_utils import save_wav


def main():

    print("=" * 45)
    print("Qazaq Voice - Audio Processing Demo")
    print("=" * 45)

    input("Press Enter to start recording...")

    try:
        audio, sample_rate = record_audio(duration=5)

        audio = preprocess_audio(audio)

        rms = calculate_rms(audio)
        peak = calculate_peak(audio)

        duration = len(audio) / sample_rate

        print("\nAudio information:")
        print(f"Sample rate: {sample_rate} Hz")
        print(f"Samples: {len(audio)}")
        print(f"Duration: {duration:.2f} seconds")
        print(f"RMS: {rms:.6f}")
        print(f"Peak: {peak:.6f}")

        if is_silent(audio):
            print("Warning: Audio signal is too quiet.")

        path = save_wav(
            audio,
            sample_rate,
            "local_audio/test_recording.wav"
        )

        print(f"Audio saved: {path}")

    except Exception as error:
        print(f"Audio processing error: {error}")


if __name__ == "__main__":
    main()
