
import numpy as np


SAMPLE_RATE = 16000
CHANNELS = 1
DEFAULT_DURATION = 5


def record_audio(
    duration: float = DEFAULT_DURATION,
    device=None
) -> tuple[np.ndarray, int]:

    if not 0 < duration <= 30:
        raise ValueError(
            "Recording duration must be between 0 and 30 seconds."
        )

    # Import the device backend only when actual capture is requested.
    # This keeps typed input and mocked audio tests usable without PortAudio.
    import sounddevice as sd

    sample_rate = SAMPLE_RATE

    try:
        sd.check_input_settings(
            device=device,
            samplerate=sample_rate,
            channels=CHANNELS,
            dtype="float32"
        )

    except sd.PortAudioError:
        device_info = sd.query_devices(device, "input")
        sample_rate = int(device_info["default_samplerate"])

        sd.check_input_settings(
            device=device,
            samplerate=sample_rate,
            channels=CHANNELS,
            dtype="float32"
        )

    frames = int(duration * sample_rate)

    print(f"Recording for {duration} seconds...")

    audio = sd.rec(
        frames,
        samplerate=sample_rate,
        channels=CHANNELS,
        dtype="float32",
        device=device
    )

    status = sd.wait(ignore_errors=False)

    if status:
        raise RuntimeError(f"Audio recording error: {status}")

    print("Recording completed.")

    return audio, sample_rate
