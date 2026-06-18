import subprocess
import webbrowser
import os
import pyautogui
import urllib.parse

from memory import remember, recall

def execute(command):

    command = command.lower().strip()

    # Chrome
    if "stop" in command and "jarvis" in command:
        return "EXIT"

    elif "chrome" in command:
        subprocess.Popen(["start", "chrome"], shell=True)
        return "Opening Chrome"

    # Notepad
    elif "notepad" in command:
        subprocess.Popen(["notepad.exe"])
        return "Opening Notepad"

    # Calculator
    elif "calculator" in command or "calc" in command:
        subprocess.Popen(["calc.exe"])
        return "Opening Calculator"

    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    elif "github" in command:
        webbrowser.open("https://github.com")
        return "Opening GitHub"

    elif "linkedin" in command:
        webbrowser.open("https://linkedin.com")
        return "Opening LinkedIn"


    elif command.startswith("google") or command.startswith("search"):

        query = command.replace("google", "", 1).strip()

        if query:
            url = (
                    "https://www.google.com/search?q="
                    + urllib.parse.quote(query)
            )

            webbrowser.open(url)

            return f"Searching for {query}"

        return "What would you like me to search for?"
    elif command.startswith("remember"):

        text = command.replace("remember", "", 1).strip()

        if " is " in text:
            key, value = text.split(" is ", 1)

            remember(key.strip(), value.strip())

            return f"I will remember that {key} is {value}"

        return "Please tell me what to remember."


    elif command.startswith("what is"):

        key = command.replace("what is", "", 1).strip()

        value = recall(key)

        if value:
            return f"{key} is {value}"

        return f"I do not remember {key}"

    elif "downloads" in command:

        os.startfile(os.path.join(os.path.expanduser("~"), "Downloads"))

        return "Opening Downloads"


    elif "documents" in command:

        os.startfile(os.path.join(os.path.expanduser("~"), "Documents"))

        return "Opening Documents"


    elif "desktop" in command:

        os.startfile(os.path.join(os.path.expanduser("~"), "Desktop"))

        return "Opening Desktop"

    elif "screenshot" in command:

        screenshot = pyautogui.screenshot()

        screenshot.save("screenshot.png")

        return "Screenshot taken"
    else:
        return None