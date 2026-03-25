import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Set voice (optional but recommended)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        print("Could not understand.")
        return ""

def take_action(command):
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + current_time)

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        return False

    else:
        speak("I did not understand that command")

    return True


# Main Loop
running = True
while running:
    command = listen()
    if command != "":
        running = take_action(command)