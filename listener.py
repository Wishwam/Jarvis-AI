import sounddevice as sd
import soundfile as sf

def listen():
    sample_rate = 16000
    duration = 5

    print("Listening...")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate = sample_rate,
        channels = 1,
        dtype="float32"
    )

    sd.wait()

    sf.write("command.wav", audio, sample_rate)
    return"command.wav"