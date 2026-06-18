import whisper

model = whisper.load_model("base")

def detect_wakeword(audio_file):

    result = model.transcribe(audio_file)

    text = result["text"].lower().strip()

    print("Wake Word Check:", text)

    return "jarvis" in text