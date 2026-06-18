from memory import get_all_memories
import requests

def ask_ai(prompt):

    memories = get_all_memories()

    memory_text = ""

    for key, value in memories.items():

        memory_text += f"{key}: {value}\n"

    full_prompt = f"""
You are Jarvis, a helpful AI assistant.

Known information about the user:

{memory_text}

Answer briefly and naturally.

User: {prompt}
"""

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gemma3:1b",
                "prompt": full_prompt,
                "stream": False
            }
        )

        data = response.json()

        return data["response"]

    except Exception as e:

        return f"AI Error: {e}"