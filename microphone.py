import sounddevice as sd
import soundfile as sf
import numpy as np

duration = 10
sample_rate = 16000

print("Speak LOUDLY for 10 seconds...")

audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="float32",
    device=1
)

sd.wait()

print("Max volume:", np.max(np.abs(audio)))

sf.write("test.wav", audio, sample_rate)

print("Saved test.wav")