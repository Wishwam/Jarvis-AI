import whisper

print("Loading model...")

model = whisper.load_model("base")

print("Model loaded")

print("Transcribing...")

result = model.transcribe("test.wav")

print("RESULT:")
print(result)

print("TEXT:")
print(result["text"])