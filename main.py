import webbrowser
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import os
import pyautogui
import subprocess

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

# Ensure there are multiple voices available
if len(voices) > 1:
    print(voices[1].id)
else:
    print(voices[0].id)

# Set the desired voice
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good morning!")

    elif hour >= 12 and hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")

    speak("I am BAKASUR, sir. Please tell me how I can help you.")

def takeCommand():
    # Create a Recognizer object
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again, please...")
        return "none"
    return query

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak("Sorry, I couldn't find any results for your query on Wikipedia.")
            except wikipedia.exceptions.DisambiguationError as e:
                speak("There are multiple results for this query. Please be more specific.")
                print(e.options)

        elif 'open youtube' in query:
            speak("Opening YouTube.")
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            speak("Opening Google.")
            webbrowser.open("google.com")

        elif 'open new tab' in query:
            speak("Opening a new tab.")
            pyautogui.hotkey('ctrl', 't')

        elif 'close window' in query:
            speak("Closing the current window.")
            pyautogui.hotkey('alt', 'f4')

        elif 'open whatsapp' in query:
            speak("Opening WhatsApp.")

            whatsapp_path = "C:\\Users\\<YourUsername>\\AppData\\Local\\WhatsApp\\WhatsApp.exe"
            if os.path.exists(whatsapp_path):
                subprocess.Popen(whatsapp_path)
            else:
                speak("WhatsApp application not found. Opening WhatsApp Web.")
                webbrowser.open("https://web.whatsapp.com")

        elif 'open file explorer' in query:
            speak("Opening File Explorer.")
            subprocess.Popen("explorer.exe")



        elif 'exit' in query or 'quit' in query:
            speak("Goodbye, SIDDHIII . Have a great day!")
            break
