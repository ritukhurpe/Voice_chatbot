import speech_recognition as sr
import pyttsx3
from google import genai

# Enter your Gemini API key
API_KEY = "AQ.Ab8RN6LH5pxZTPNRz-AeR5GNMoF_sh7wmt4zzzpbMYnkQCWdqA"

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)

# Initialize microphone
recognizer = sr.Recognizer()



import re


import re

def speak(text):
    if not text:
        return

    text = str(text)

    # Remove Markdown symbols
    text = re.sub(r'[*#_`]', '', text)

    print("\nChatbot:", text)

    # Split long responses into smaller chunks
    chunks = [
        text[i:i+250]
        for i in range(0, len(text), 250)
    ]

    try:
        engine.stop()

        for chunk in chunks:
            engine.say(chunk)

        engine.runAndWait()

        print("Speech finished.")

    except Exception as e:
        print("Speech error:", e)



def listen():
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

            text = recognizer.recognize_google(audio)
            print("You:", text)
            return text

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None

        except sr.UnknownValueError:
            print("Sorry, I could not understand.")
            return None

        except sr.RequestError as e:
            print("Speech recognition error:", e)
            return None


def ask_gemini(question):
    try:
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=question
        )

        answer = response.output_text

        if not answer:
            return "I could not generate an answer."

        return answer

    except Exception as e:
        print("Gemini error:", e)
        return "Sorry, I am unable to answer right now."
    
def is_stop_command(text):
    command = text.lower().strip()
    command = re.sub(r'[^\w\s]', '', command)

    return command in [
        "stop",
        "exit",
        "quit",
        "goodbye",
        "stop chatbot"
    ]


def main():

    print("Gemini Voice Chatbot Started!", flush=True)

    speak("Hello! I am your Gemini voice assistant.")

    while True:

        question = listen()

        if question is None:
            continue

        if is_stop_command(question):
            speak("Goodbye!")
            break

        print("Sending question to Gemini...", flush=True)

        answer = ask_gemini(question)

        speak(answer)

    print("Chatbot closed successfully.", flush=True)


if __name__ == "__main__":
    main()
