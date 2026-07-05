import pyttsx3
from colorama import init, Fore

init(autoreset=True)

lines = [
    (Fore.LIGHTBLUE_EX, "Happy Birthday to you"),
    (Fore.LIGHTYELLOW_EX, "Shokhrukh"),
    (Fore.LIGHTRED_EX, "Happy Birthday to you"),
    (Fore.LIGHTGREEN_EX, "Kamron"),
    (Fore.LIGHTWHITE_EX, "Happy Birthday to you")
]

engine = pyttsx3.init()

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[51].id)

engine.setProperty('rate', 70)  # default 200

for color, text in lines:
    print(color + text)
    engine.say(text)

engine.runAndWait()