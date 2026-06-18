import whisper

from memory import recall
from memory import remember
from listener import listen
from commands import execute
from voice import speak
from wakeup import detect_wakeword
from ai import ask_ai
from memory import get_all_memories

print("Loading Jarvis...")

model = whisper.load_model("base")

speak("Jarvis is online")

active = False

while True:

    if not active:

        print("Waiting for wake word...")

        audio_file = listen()

        if detect_wakeword(audio_file):

            speak("Yes Boss")

            active = True

        continue

    # Active mode

    audio_file = listen()

    result = model.transcribe(audio_file)

    command = result["text"].lower().strip()

    print("You said:", command)

    # Smart Memory
    if command.startswith("my ") and " is " in command:
        key, value = command.split(" is ", 1)

        key = key.replace("my ", "").strip()

        remember(key, value)

        speak(f"I will remember your {key}")

        continue
    # Smart Recall

    if command.startswith("what is my "):

        key = command.replace("what is my ", "").replace("?", "").strip()

        value = recall(key)

        if value:

            speak(f"Your {key} is {value}")

        else:

            speak(f"I do not remember your {key}")

        continue

    if "show memories" in command:
        memories = get_all_memories()

        print(memories)

        speak(f"I have {len(memories)} memories stored")

        continue



    if "sleep jarvis" in command:
        speak("Going to sleep")
        active = False
        continue

    if "stop jarvis" in command:
        speak("Shutting down. Goodbye Boss.")
        break

    response = execute(command)

    if response == "EXIT":
        speak("Shutting down. Goodbye Boss.")
        break

    if response is None:

        speak("Thinking")

        response = ask_ai(command)

        print("\nAI:", response)

        speak(response[:150])

    else:

        speak(response)
